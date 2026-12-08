# Architecture overview

RT-TVR has five planes: trusted management (Ludus/Proxmox), analysis and artifact quarantine, disposable reference targets, passive observation, and protected evidence/analytics. Splunk is a searchable copy, not the sole source of truth. Separate administrative identities, storage and access policies for the observer and test workloads. The range is suitable for benign software assurance, controlled functional tests and telemetry correlation; high-risk unknown binaries require a separately approved containment assessment.

See [topology](network-topology.md), [security boundaries](security-boundaries.md), [evidence design](evidence-architecture.md) and [sizing](sizing.md).
