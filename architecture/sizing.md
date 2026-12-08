# Initial capacity estimates

| Component | Minimal RAM/vCPU | Enterprise RAM/vCPU |
|---|---:|---:|
| Splunk | 16/8 | 16/8 |
| Windows Server | 8/4 | 8/4 |
| Linux | 8/4 | 8/4 |
| Analysis | 8/4 | 8/4 |
| Suricata | 4/4 | 8/4 |
| Zeek + PCAP | 8/4 | 8/4 |
| Snort | — | 8/4 |
| Windows workstation | — | 8/4 |
| Identity fixture | — | 8/4 |
| Web fixture | — | 4/2 |
| Dedicated PCAP | — | 4/2 |
| Evidence VM | — | 4/2 |
| Router (estimated) | 2/2 | 2/2 |
| **Total** | **54/30** | **94/48** |

Suggested host: 64 GB RAM is tight for minimal; 96 GB is preferable. Enterprise: 128 GB RAM or more. Allocate separate fast storage for snapshots and evidence; 2 TB/4 TB starting estimates, not guarantees. Reserve hypervisor headroom and measure indexing, capture rates and CPU utilization. PCAP decimal GB ≈ average Mbps × capture hours × 3600 / 8000; add headroom for overhead and rotation. Enterprise Zeek VM need not capture full packets when dedicated capture VM is deployed. Actual retention and Splunk licensing depend on measured ingest. Identity/web VMs in example are blank fixture hosts, not configured domain controllers or vulnerable applications.
