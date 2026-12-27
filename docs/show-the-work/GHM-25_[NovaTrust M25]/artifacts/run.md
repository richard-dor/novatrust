# SYS008-DRAFT | Recorded run

26 December 2026 · Python 3.12.16 · MCP SDK 1.29.0 · synthetic identities and simulated approval.

From development/agent run `python -m unittest -v`, `python demo.py --simulate` and `python demo.py --failure-demo`. Each invocation starts a separate sequence. Compare event order, decision_seq, request IDs, tool witnesses and outcomes. Times vary.

12 local tests passed, including four AG05 regressions covering event order, an exception after a queue change, loss of the outcome sink and an MCP tool failure. This is local evidence only. CI on PR #34 predates these changes.

The standard run recorded seven decisions and two SUCCESS receipts. The failure run recorded one ALLOW followed by FAILURE. The CSV pairs each dispatch with its receipt. Pending and blocked requests have no receipt. Only the demonstration client adds witness counts to exported decisions.

A tool exception does not establish rollback. The request stays consumed. If the sink fails before dispatch, the gateway blocks the action. If it fails afterwards, the client receives an error and the actual outcome remains in emergency memory. Reconcile any side effects before considering a new request. A process crash can still lose in-memory records.

P015 and P016 are fictional. These runs do not establish independent human authentication, durable retention, tamper resistance, legal applicability or operational approval. No live tickets or delivery services were used.

## SHA-256 fingerprints

File | Digest
---|---
demo.py | `903c9af05e5593c5a5f1607a7875a838013752ea77e291eef9525810d553c6d4`
gateway.py | `abaff92fd748ce2327333bbb91986f0997d78b034fc7a9ab85ca626e168148ef`
policy.json | `2c7c3b204e4a2479e5f81d37beff0e8724ba12cc27f99b1294c7c5b5cef27890`
requirements.txt | `b1a0e8947a80d3222c56a9b748ee0e4f7f19ce3273c76db72da57b0ff7b105ca`
test_gateway.py | `7c0f715cc3b566e718540c4ebfd567d40c58a33f33e171b5e3d430e018214d03`
decisions.jsonl | `de8e854e5fc466768cb9fa98bfe0786a7e2e6c281ca15e9c95a8cf132a065626`
failure.jsonl | `9a9be4c10d9cc446d97ed2ad985c8bd694364c3b8e3c97e227b0a7056f8548f6`
verification.csv | `1f26d0bed3124fe4903b51b664d32b985ad59b40cba1854acfc892966f53ea1b`
