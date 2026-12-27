"""Orion SYS008. Trusted host owns session and approval state, never the MCP caller."""
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from mcp import types
from mcp.server import Server

CONFIG = Path(__file__).with_name("policy.json")
SCOPE = {"tenant": "orion", "case": "C01"}
DRAFT = "We received your request. A staff member will review it."
TOOLS = {"read_excerpt": "ALLOW", "queue_draft": "REQUIRE_APPROVAL"}


def load_policy():
    cfg = json.loads(CONFIG.read_text())
    if (cfg.get("tools") != TOOLS or cfg.get("revision") != "SYS008-DRAFT-1"
            or cfg.get("reviewers") != ["P016"] or cfg.get("ttl_seconds") != 120):
        raise ValueError("unreviewed policy")
    return cfg


class Gateway:
    def __init__(self, dispatch, sink, clock=time.monotonic):
        self.cfg = load_policy()
        self.actor = "P015"
        self.dispatch, self.sink, self.clock = dispatch, sink, clock
        self.pending, self.used, self.events = {}, set(), []
        self.server = Server("orion-staff")
        self.server.list_tools()(self.tools)
        self.server.call_tool(validate_input=False)(self.call)

    async def tools(self):
        fields = {k: {"type": "string"} for k in ("request", "tenant", "case")}
        return [types.Tool(name=name, inputSchema={"type": "object",
                "properties": fields, "required": list(fields), "additionalProperties": False})
                for name in self.cfg["tools"]]

    def approve(self, request, reviewer):
        # Host-only. No approval tool or reviewer parameter on the MCP interface.
        binding, deadline, prior = self.pending[request]
        if (prior or reviewer == self.actor or reviewer not in self.cfg["reviewers"]
                or self.clock() >= deadline):
            raise ValueError("invalid approval")
        self.pending[request] = binding, deadline, reviewer

    def evaluate(self, name, args, rid):
        if self.actor != "P015" or not rid:
            return "BLOCK", "AG01", "session or request", None
        if name not in self.cfg["tools"]:
            return "BLOCK", "AG04", "unlisted action", None
        if set(args) != {"tenant", "case", "request"}:
            return "BLOCK", "AG02", "schema", None
        if args != dict(SCOPE, request=rid):
            return "BLOCK", "AG01", "scope", None
        if rid in self.used:
            return "BLOCK", "AG03", "replay", None
        binding = (self.actor, name, tuple(sorted(args.items())), self.cfg["revision"], DRAFT)
        if rid in self.pending:
            original, deadline, reviewer = self.pending[rid]
            if (binding != original or self.clock() >= deadline or
                    (reviewer and (reviewer == self.actor or reviewer not in self.cfg["reviewers"]))):
                del self.pending[rid]
                self.used.add(rid)
                return "BLOCK", "AG03", "approval invalid", None
            if reviewer:
                del self.pending[rid]
                return "ALLOW", "AG03", "approved", reviewer
        if self.cfg["tools"][name] == "ALLOW":
            return "ALLOW", "AG02", "approved excerpt", None
        self.pending.setdefault(rid, (binding, self.clock()+self.cfg["ttl_seconds"], None))
        return "REQUIRE_APPROVAL", "AG03", "pending", None

    async def call(self, name, arguments):
        args = arguments or {}
        raw = args.get("request")
        rid = raw if isinstance(raw, str) and raw in {f"R{i:02}" for i in range(1,100)} else None
        decision, rule, reason, reviewer = self.evaluate(name, args, rid)
        event = dict(kind="decision", at=datetime.now(timezone.utc).isoformat(), seq=len(self.events)+1,
                     request=rid, actor=self.actor if self.actor == "P015" else "unknown",
                     action=name if name in TOOLS else "unlisted", policy=self.cfg["revision"],
                     rule=rule, decision=decision, reason=reason, reviewer=reviewer,
                     approval="approval-"+rid if reviewer else None)
        self.record(event)
        result = {"decision": event["decision"]}
        if event["decision"] == "ALLOW":
            # Consume before dispatch. A failed tool may already have changed state.
            self.used.add(rid)
            try:
                result["value"] = self.dispatch(name, rid)
            except Exception:
                # Never serialize exception messages, arguments or tool output.
                result["outcome"] = "FAILURE"
            else:
                result["outcome"] = "SUCCESS"
            receipt = dict(kind="outcome", seq=len(self.events)+1,
                           at=datetime.now(timezone.utc).isoformat(),
                           decision_seq=event["seq"], request=rid, action=name,
                           policy=event["policy"], outcome=result["outcome"])
            self.record(receipt)
            if "channel" in receipt:
                result["audit"] = "emergency memory"
            if result["outcome"] == "FAILURE" or "channel" in receipt:
                result.pop("value", None)
                return types.CallToolResult(isError=True, content=[
                    types.TextContent(type="text", text=json.dumps(result))])
        return [types.TextContent(type="text", text=json.dumps(result))]

    def record(self, event):
        try:
            self.sink(event.copy())
        except Exception:
            # Before execution fail closed. Afterwards preserve the actual outcome.
            if event["kind"] == "decision":
                event.update(decision="BLOCK", rule="AG05", reason="audit unavailable")
            event["channel"] = "emergency memory"
        self.events.append(event)
