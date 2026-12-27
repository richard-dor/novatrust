# Shift Orchard kickoff speaker notes

Use one minute per [slide](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/saas/kickoff.md), including the questions and screen
changes. These are rehearsal notes for a fictional exercise. The timing is
an estimate. No recording or audit outcome is represented here.

## 0–1 minute · Answer the renewal question

A customer asks whether we can send our SOC 2 report before renewal.
Here is our answer today. We have a security readiness plan and can
discuss its scope. We have no report to share.

Sales, please ask which services the customer relies on, whether they
need evidence over a period and when they need it. Write those answers
in the renewal record. We propose starting with Type 1 because we can
work toward showing how controls are designed at a specific date.
If the customer needs Type 2, we need evidence of operation over an
agreed period. We cannot promise that by day 30.

## 1–2 minutes · Trace a roster

Picture a manager uploading next week’s shifts. Follow one employee’s
name from the browser to the API, then to the roster database and a
backup. Now imagine that employee calls support. Who can see the record?
Does the notification email include the name, or only a link?

Engineering, draw each transfer and label the system that authorizes it.
Operations, bring the hosting and email provider responsibility lists.
Mark any task that falls to us, including configuration of access to
backups. If payroll supplies identities to the application, draw that
connection too. We need to resolve that boundary before sampling.

## 2–3 minutes · Test a departure

Imagine an administrator leaves at noon. Operations receives a departure
notice and disables the account at noon. Are we done?

Give the room a moment to answer. Ask about existing sessions and keys.
Suppose the session log shows access until two and the key inventory
is missing. We have two issues. Session access continued after separation.
We also cannot establish whether keys were removed. Keep both visible.

Operations should identify the owner of the session service, obtain the
key records and arrange another check. Keep the original times even if
the follow-up succeeds. The reviewer needs to see what happened at noon.

## 3–4 minutes · Review the evidence

Open the [tracker](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/saas/tracker.csv). Follow CTL01 across days one, eleven
and twenty-one. First identify the owner and design. Then assemble
the evidence. Finally ask another person to challenge it.

For each export, record the system, collection time, filters, owner and
number of records. Compare the full departure count with the number
of people matched to accounts before choosing a sample. If a contractor
has no match, investigate the gap. Keep originals restricted and replace
names with consistent codes in review copies. Record unresolved questions
with the owner and agree when the reviewer will check again.

## 4–5 minutes · Decide whether to proceed

On day 30 the assurance lead brings the ten control reviews to the
director. For each open issue, ask what can go wrong, who is responsible
and what evidence would change our decision. A delivery alert alone
cannot tell us how long the underlying logs remain available. Ask for
the retention setting and verify that older records can be retrieved.

If a critical design remains unclear, defer the assessment and set the
next review date. Otherwise, take the proposed scope to the auditor.
Sales can then update the customer using the recorded decision. Before
we close, which system or person have we left out of our roster journey?
