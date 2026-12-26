# GHM 25 · NovaTrust M25 | Agent governance enforced in code

*Orion Dynamics · SYS008-DRAFT · Local MCP demonstration*

## 1. Name the job

**Anthropic, Security Risk and Compliance, Agent Security**  
[Original job posting](https://job-boards.greenhouse.io/anthropic/jobs/5443871008)  
Get Hired Month · Project 25

## 2. What the job asks for

Define how agents handle sensitive information, decide which actions need a person and connect each rule to ISO/IEC 27001, ISO/IEC 42001 and the EU AI Act. Demonstrate those decisions on a working agent interface.

## 3. What I built

I placed a policy check between an MCP client and two local staff tools for the support workflow introduced in M24. Staff can read an approved excerpt. Adding a fixed redacted draft to a simulated queue requires a reviewer. No tool can send it to a customer.

- [One-page agent standard](artifacts/agent-standard.md) and [six-rule crosswalk](artifacts/mapping.md)
- [Enforcement configuration](../../../development/agent/policy.json) and [MCP server](../../../development/agent/gateway.py)
- [Client, reviewer prompt and tool counter](../../../development/agent/demo.py) and [tests](../../../development/agent/test_gateway.py)
- [Observed decisions](artifacts/decisions.jsonl), [seven-case results](artifacts/verification.csv) and [source fingerprints](artifacts/run.md)

**Run from the repository root** with Python 3.12 and the [isolated demo dependency](../../../development/agent/requirements.txt).

```sh
cd development/agent
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest -v
.venv/bin/python demo.py
```

At the prompt inspect the draft. Type APPROVE within 120 seconds to queue it once. Any other answer stops the run. For the recorded automated scenario use `.venv/bin/python demo.py --simulate` instead. That option simulates a reviewer. The console path was tested with scripted input. Neither run proves a real person's identity.

**Read the result.** Event 1 allowed a read. Event 2 blocked another tenant. Events 3–5 show the same request waiting for approval, entering the queue once and failing on replay. Event 6 tested an unlisted delivery tool, so the SDK can warn about an unknown tool. Event 7 lost its audit sink and blocked the read. The last record comes from the emergency observer.

## 4. A picture is worth a thousand words

![SYS008](artifacts/system.svg)

## 5. Defensible business value

Of seven calls, two reached a tool. One draft entered the queue even though the approved request was submitted twice. The support lead can check for duplicate work and cross-tenant access without using live tickets. This exercise measures behavior, not financial savings.

## 6. Real-world production considerations

Replace host fixtures with authenticated staff and independent reviewer sessions. Remove the simulation switch from production, enforce atomic approval consumption across workers and expire stale requests. Use durable protected audit storage with reconciliation against tool receipts. Keep human review before delivery. Establish lawful retention and assess applicability before making any compliance claim.

## 7. Lessons learned

An approval request and a completed action can share a request ID. Counting log rows would overstate work performed. Comparing each decision with the tool counter exposed the difference. The outage case also showed why a failed logger cannot be its own witness.
