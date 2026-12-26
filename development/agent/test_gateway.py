import contextlib
import io
import json
import unittest
from unittest.mock import patch
from gateway import Gateway, SCOPE
from demo import run, StaffTools


class Controls(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.now = 0
        self.tools = StaffTools()
        self.g = Gateway(self.tools, lambda e: None, lambda: self.now)

    async def invoke(self, tool="queue_draft", **changes):
        args = dict(SCOPE, request="R01")
        args.update(changes)
        reply = await self.g.call(tool, args)
        return json.loads(reply[0].text)["decision"]

    async def test_mcp(self):
        with contextlib.redirect_stdout(io.StringIO()):
            rows = await run()
        self.assertEqual([r["decision"] for r in rows],
                         "ALLOW BLOCK REQUIRE_APPROVAL ALLOW BLOCK BLOCK BLOCK".split())
        self.assertEqual([r["dispatches"] for r in rows], [1,0,0,1,0,0,0])
        self.assertEqual([r["queue_depth"] for r in rows], [0,0,0,1,1,1,1])
        self.assertEqual(rows[-1]["reason"], "audit unavailable")

    async def test_console(self):
        for answer, count in [("no",3), ("APPROVE",7)]:
            with patch("builtins.input", return_value=answer), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(len(await run(True)), count)

    async def test_self_approval(self):
        await self.invoke()
        with self.assertRaises(ValueError):
            self.g.approve("R01", "P015")
        self.assertFalse(self.tools.calls)

    async def test_expiry(self):
        await self.invoke()
        self.g.approve("R01", "P016")
        self.now = 120
        self.assertEqual(await self.invoke(), "BLOCK")
        self.assertFalse(self.tools.calls)

    async def test_revocation(self):
        await self.invoke()
        self.g.approve("R01", "P016")
        self.g.cfg["reviewers"].clear()
        self.assertEqual(await self.invoke(), "BLOCK")
        self.assertFalse(self.tools.calls)

    async def test_context(self):
        for key in ("actor", "revision", "tool", "case", "tenant"):
            self.setUp()
            await self.invoke()
            self.g.approve("R01", "P016")
            if key == "actor":
                self.g.actor = "unknown"
            if key == "revision":
                self.g.cfg["revision"] = "changed"
            args = {key:"changed"} if key in ("case","tenant") else {}
            self.assertEqual(await self.invoke("read_excerpt" if key=="tool" else "queue_draft", **args), "BLOCK")
            self.assertFalse(self.tools.calls)

    async def test_schema_and_privacy(self):
        for kwargs in ({"text":"private body"}, {"reviewer":"P016"}, {"request":"private body"}):
            self.assertEqual(await self.invoke(**kwargs), "BLOCK")
        self.assertNotIn("private body", str(self.g.events))
        self.assertFalse(self.tools.calls)

    async def test_missing_policy(self):
        with patch("gateway.CONFIG") as config:
            config.read_text.side_effect = FileNotFoundError()
            with self.assertRaises(FileNotFoundError):
                Gateway(self.tools, print)
