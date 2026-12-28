# System owner review sheets

**Orion Dynamics · 15 December 2026 · Three unsigned packets**

Review each account, including those with no automated flag. Record whether to retain, modify, revoke or investigate access and explain why. For an unresolved item, identify the action owner and due date. The lines below are for completion by the assigned reviewer.

[Generated JSON](quarterly.json) · [Findings](findings.md) · [Workpaper](workpaper.md) · [Case study](../README.md)

## AWS

2 declared · 2 examined · 1 flagged

| Account | Person | Enabled | Admin | Approval | Review item |
|---|---|---|---|---|---|
| A01 | P002 | Yes | Yes | Yes | No flag |
| A02 | Unmatched | Yes | No | N/A | AR-03 |

Confirm the continuing need for P002’s approved administrative access. Determine who controls A02 before authorizing retention.

| Account | Disposition and rationale | Evidence reference | Action owner and due date |
|---|---|---|---|
| A01 | | | |
| A02 | | | |

**Reviewer** ____________________  **System decision** ____________________  **Date** __________

## GitHub

2 declared · 2 examined · 1 flagged

| Account | Person | Enabled | Admin | Approval | Review item |
|---|---|---|---|---|---|
| A01 | P005 | Yes | Yes | No | AR-02 |
| A02 | P012 | No | No | N/A | No flag |

Confirm why P005 has administrative privileges. Keep P012’s disabled record as evidence for GitHub only.

| Account | Disposition and rationale | Evidence reference | Action owner and due date |
|---|---|---|---|
| A01 | | | |
| A02 | | | |

**Reviewer** ____________________  **System decision** ____________________  **Date** __________

## Identity provider

2 declared · 2 examined · 2 flagged

| Account | Person | Enabled | Admin | Approval | Review item |
|---|---|---|---|---|---|
| A01 | P012 | Yes | No | N/A | AR-01 |
| A02 | P005 | Yes | Yes | Unknown | AR-04 |

Investigate P012’s enabled identity first. Obtain separate approval evidence for P005’s administrative role.

| Account | Disposition and rationale | Evidence reference | Action owner and due date |
|---|---|---|---|
| A01 | | | |
| A02 | | | |

**Reviewer** ____________________  **System decision** ____________________  **Date** __________

N/A means the administrative approval test does not apply. Unknown means an administrative grant has no recorded approval value. Blank fields are unanswered. Record completed decisions in the controlled review record, never in a public repository.
