# SYS008-DRAFT | Recorded run

26 December 2026 · Python 3.12.16 · MCP SDK 1.29.0 · synthetic identities and simulated approval.

From development/agent run `python demo.py --simulate` and `python -m unittest -v`. Compare decision order, request IDs, dispatch counts and queue depth. Timestamps vary. No network service, ticket system, independent human signoff or live delivery was used.

Eight tests passed covering the MCP sequence, scripted console acceptance and decline, self-approval, expiry, reviewer removal, binding changes, unexpected data and missing configuration. An additional 252 tests passed on the local combined development candidate with the agent added. This is local evidence, not GitHub CI.

The host supplies P015 and the fictional reviewer P016. Each event records the gateway decision and a separate count from the staff tool implementation in the same process. The synthetic log is not tamper-proof. A sink failure leaves only the emergency observer. Human authentication, retention, operating governance and external mapping review remain open.

## SHA-256 fingerprints

File | Digest
---|---
demo.py | `4088051102a2fb6df1a6ba8e9cbc1540bdb8360a7f3de55aa5409ae4d49f7325`
gateway.py | `063ba3ad65e4e97368aca6581b4a48fbe6392d82069e136f4f7d587c9ee4a0f6`
policy.json | `2c7c3b204e4a2479e5f81d37beff0e8724ba12cc27f99b1294c7c5b5cef27890`
requirements.txt | `b1a0e8947a80d3222c56a9b748ee0e4f7f19ce3273c76db72da57b0ff7b105ca`
test_gateway.py | `309d51a683b572cbb4d0c7177535dd660bd0948745e776226c6f26fc879ce293`
decisions.jsonl | `107afc274e34ae29163ba0d52b52b22e0fd43f860702c6073e222b07f14d9c5d`
verification.csv | `ad12d46c5df85dfdddb4a8f76a5dce59d6c6245893ced023db25f397d9a58b63`
