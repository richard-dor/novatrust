# M04 · Evidence requests and SOC 2 register · Synthetic Orion Dynamics

[Download CSV](requests.csv) · [Catalog](../README.md)

| Case | Evidence | Control | Candidate CC | Owner | Subject | Source | Request | Observed on | Receipt | Review | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | E11 | CTL01 | CC6.2 | P007 | A01 | access.SYS002 | HR departure list and directory export | 2026-12-15 | received | Reviewed | FAIL |
| Baseline | E12 | CTL02 | CC6.3 | P007 | A02 | access.SYS002 | Privilege grant and approval ticket | 2026-12-15 | received | Pending review | FAIL |
| Baseline | E13 | CTL03 | CC6.1 | P003 | SYS004 | cloud-config.SYS004 | Storage encryption settings | 2026-12-15 | received | Reviewed | PASS |
| Baseline | E14 | CTL04 | CC6.6 | P003 | SYS004 | cloud-config.SYS004 | Effective storage access policy | 2026-12-15 | received | Reviewed | FAIL |
| Baseline | E15 | CTL05 | CC7.2 | P002 | SYS003 | cloud-config.SYS003 | Cloud trail configuration | 2026-12-15 | received | Pending review | PASS |
| Baseline | E16 | CTL06 | CC6.1 | P007 | A02 | access.SYS002 | Privileged sign-in policy | 2026-12-15 | received | Reviewed | PASS |
| Baseline | E17 | CTL07 | CC6.7 | P002 | SYS001 | cloud-config.SYS001 | Processor endpoint configuration | 2026-12-15 | received | Reviewed | PASS |
| Baseline | E18 | CTL08 | CC9.2 | P002 | SYS005 | cloud-config.SYS005 | Processor assurance review record | 2026-12-15 | received | Pending review | PASS |
| Baseline | E19 | CTL09 | CC7.5 | P002 | SYS001 | cloud-config.SYS001 | Restore drill log | 2026-12-15 | received | Reviewed | PASS |
| Baseline | E20 | CTL10 | CC7.2 | P002 | SYS003 | cloud-config.SYS003 | Retention settings and dated log sample | Unavailable | missing | Awaiting upload | UNKNOWN |
| Stale drill | E13 | CTL03 | CC6.1 | P003 | SYS004 | cloud-config.SYS004 | Storage encryption settings | 2026-12-14 | stale | Refresh required | UNKNOWN |
