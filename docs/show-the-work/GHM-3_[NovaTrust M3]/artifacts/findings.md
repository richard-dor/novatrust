# Access exceptions and recommended actions

**Orion Dynamics · 15 December 2026 · Decision brief for system owners**

Keep the quarterly review open. Prioritize the former operator’s enabled identity account. Then verify the administrative grants and establish ownership of the unmatched cloud account. The records show potential exposure. They do not establish that anyone used the access.

[Exception register](exceptions.csv) · [System review sheets](packets.md) · [Workpaper](workpaper.md) · [Case study](../README.md)

## Four accounts require decisions

### AR-01 · Former operator retains access

**Identity provider / A01 · Proposed owner — Identity operations**

P012 is inactive in the workforce roster. GitHub A02 is disabled, but the identity account remains enabled. Confirm the departure time and restrict access under the offboarding procedure. Check for surviving sessions and downstream grants.

**Evidence for closure** — Dated disablement record, session review and a fresh export tied to P012.

### AR-02 · Administrative access marked unapproved

**GitHub / A01 · Proposed owner — GitHub owner**

P005 is active. The administrative grant is enabled and its approval flag is false. Review the grant history and remove unsupported privileges. Any continued access needs an authorized decision.

**Evidence for closure** — Grant history and a removal record or valid authorization for the exact role, followed by a fresh export.

### AR-03 · Enabled account has no matched owner

**AWS / A02 · Proposed owner — Cloud operations**

The account has no person identifier. Its purpose and owner cannot be established from the extract. Determine whether it belongs to a person or a service before deciding how to restrict it.

**Evidence for closure** — Verified owner and purpose, supporting identity records and an updated account inventory or deactivation record.

### AR-04 · Administrative approval is unknown

**Identity provider / A02 · Proposed owner — Identity governance**

P005 holds an enabled administrative role. The approval field is empty. Request the original authorization for this system. A GitHub decision cannot establish approval for this grant.

**Evidence for closure** — Dated approval matching the role and review period, or verified removal if authorization cannot be established.

## Decision requested

Assign each exception to a named owner with a due date. Record the disposition and evidence in the [review sheets](packets.md). No action, risk acceptance or reviewer approval has been recorded in this example.
