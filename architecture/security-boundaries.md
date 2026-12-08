# Security boundaries and threat model

| Hazard | Control | Qualification |
|---|---|---|
| Unauthorized outbound traffic | Upstream deny, testing mode, no external allowlist | TVR-003 |
| Workload reaches management | Separate admin network, ACL, unique credentials | TVR-004 |
| Same-VLAN or routed blind spot | Qualified passive feed per required path | TVR-006/007 |
| Sensor or index tampering | Separate accounts, receiver-only ingestion, protected raw evidence | TVR-021 |
| Rollback destroys evidence | Observer snapshot=false; export outside range before restoration | TVR-016/017 |
| Monitoring silently fails | Health checks, fail closed on missing mandatory evidence | TVR-018 |
| Unreviewed changes | Hashes, version records, review and requalification | TVR-022/025 |
| Resource exhaustion | Quotas, disk alerts, bounded fixture workloads | TVR-019/024 |

Stop criteria: unexpected external traffic, uncontrolled changes, missing sensor evidence, full disk, unknown scope or management access. Stop via trusted management; preserve protected evidence before restoring targets. Do not rely on software firewalls alone for untrusted workloads; independently review guest escape risk and use dedicated infrastructure where necessary.
