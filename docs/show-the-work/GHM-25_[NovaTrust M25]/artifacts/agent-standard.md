# Agent standard | Staff support drafting

Development standard for the fictional Orion support service SYS008. P015 owns the business workflow. The assurance lead reviews changes. This standard covers local synthetic exercises only.

1. **AG01 · Identity.** Derive the operator, case and tenant from a trusted session. Refuse mismatches, unknown identities and instructions embedded in ticket text.
2. **AG02 · Minimum access.** Permit only named tools with exact parameter schemas. Read approved policy excerpts for the current case. Reject raw personal data, secrets, unrelated files and unknown arguments.
3. **AG03 · Human control.** Require an eligible person other than the requester to approve adding a redacted draft to the simulated queue. Bind the decision to operator, tool, arguments, tenant, case, policy revision, expiry and request ID. Consume once. Recheck eligibility before dispatch.
4. **AG04 · Prohibited actions.** Deny external delivery, deployment, access changes, protected merges and releases. Approval cannot override these prohibitions. The human sender remains accountable for content.
5. **AG05 · Audit.** Before dispatch record UTC time, pseudonymous identities, request ID, rule, action, decision, reason, policy version and approval reference. Append the outcome separately. Never store ticket bodies or reusable credentials. Stop if policy or logging is unavailable.
6. **AG06 · Oversight.** Restrict evidence to authorized reviewers. Establish retention before real use. Retire synthetic logs after review under an approved disposal schedule. Investigate denials and test changes before activation. Exceptions require a separate, dated review and cannot expand this exercise.

AG01–AG05 have local demonstration evidence only. AG06 remains an operating requirement. See the rule crosswalk for candidate mappings.
