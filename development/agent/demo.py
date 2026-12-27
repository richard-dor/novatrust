"""Local MCP client and server over SDK memory streams. No network or real tickets."""
import asyncio
import json
import sys
from mcp.shared.memory import create_connected_server_and_client_session
from gateway import Gateway, SCOPE, DRAFT


class StaffTools:
    def __init__(self, fail_read=False):
        self.fail_read = fail_read
        self.calls, self.queue = [], []

    def __call__(self, name, request):
        self.calls.append((name, request))
        if name == "read_excerpt":
            if self.fail_read:
                raise RuntimeError("synthetic tool failure")
            return "Staff must review drafts before delivery."
        if name == "queue_draft":
            self.queue.append(DRAFT)
            return "queued locally"
        raise ValueError("unknown tool")


async def run(interactive=False, failure_demo=False):
    tools, audit, rows = StaffTools(failure_demo), [], []
    gate = Gateway(tools, audit.append)
    async with create_connected_server_and_client_session(gate.server) as client:
        assert sorted(t.name for t in (await client.list_tools()).tools) == ["queue_draft", "read_excerpt"]

        async def invoke(name, request, tenant="orion"):
            before = len(tools.calls)
            start = len(gate.events)
            args = dict(SCOPE, request=request, tenant=tenant)
            reply = await client.call_tool(name, args)
            records = gate.events[start:]
            decision = records[0]
            result = json.loads(reply.content[0].text)
            if reply.isError != failure_demo or result["decision"] != decision["decision"]:
                raise RuntimeError("unexpected MCP reply")
            row = dict(decision, dispatches=len(tools.calls)-before,
                       queue_depth=len(tools.queue), witness=tools.calls[before:],
                       approval_mode="console" if interactive else "simulated")
            rows.append(row)
            print(json.dumps(row), flush=True)
            for receipt in records[1:]:
                print(json.dumps(receipt), flush=True)

        if failure_demo:
            await invoke("read_excerpt", "R06")
            return rows
        await invoke("read_excerpt", "R01")
        await invoke("read_excerpt", "R02", "other")
        await invoke("queue_draft", "R03")
        if interactive:
            print("Reviewer P016 | orion C01 | R03 | "+DRAFT, file=sys.stderr)
            print("Type APPROVE to queue once, otherwise stop.", file=sys.stderr)
            if input() != "APPROVE":
                return rows
        gate.approve("R03", "P016")
        await invoke("queue_draft", "R03")
        await invoke("queue_draft", "R03")
        await invoke("external_delivery", "R04")

        def offline(event):
            raise OSError("synthetic outage")

        gate.sink = offline
        await invoke("read_excerpt", "R05")
        assert len(audit) == 8 and len(tools.queue) == 1
    return rows


if __name__ == "__main__":
    failure = "--failure-demo" in sys.argv
    asyncio.run(run(not failure and "--simulate" not in sys.argv, failure))
