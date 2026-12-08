# Network topology

| Zone | VLAN | Role | Permitted flows (initial design) |
|---|---|---|---|
| Analysis | 10 | Disposable analysis VM | Approved local test fixture paths; telemetry receiver only |
| Targets | 20 | Windows/Linux and optional reference services | Approved local fixture traffic; telemetry receiver only |
| Telemetry | 30 | Splunk and sensor management NICs | Ingestion, restricted administrator access; no workload administration |
| Capture | Dedicated mirrored feed | Passive sensor NICs | Receive-only packet copies; no IP or default route on capture NIC |
| Management/evidence | Separate trusted network/storage | Hypervisor, reviewer and protected evidence | Not reachable by test workloads |

Profiles provide VM primary interfaces and router defaults only. Install capture NICs and configure the virtual switch separately. A receive-only mirror is preferred. Ludus also documents disabling MAC learning on a **dedicated** range bridge for small packet-capture labs; this increases packet exposure and is not equivalent to an isolated receive-only mirror. Never apply it to a shared or production bridge. Confirm traffic visibility separately on each VLAN, within a host and across hosts if clustered. A routed sensor alone cannot prove east-west visibility. Verify offload, VLAN tags, duplicate copies and capture drops with benign reference flows; record the precise coverage matrix. Treat unseen traffic as unobserved, not absent.

Firewall policy: deny external, inter-VLAN and range-to-client traffic by default. Explicit rules in the profiles permit only a proposed Splunk receiver port to one host. Establish certificate-validated ingestion and receiver-side ACLs before enabling any flow; replace placeholder blocked CIDRs with actual management and production CIDRs, and enforce them outside the guest. Same-VLAN traffic requires additional guest/switch controls if stricter isolation is needed. Verify IPv4/IPv6, DNS, alternate adapters and management paths; disable unused paths. No unrestricted outbound routing for test workloads.
