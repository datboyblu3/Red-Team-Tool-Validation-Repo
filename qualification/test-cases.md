# Qualification test specifications

All cases are initially NOT_RUN. Use authorized harmless fixtures, document approved thresholds before running, stop on unexpected behavior and attach independently collected evidence.

## TVR-001 — Infrastructure deployment

**Precondition / fixture:** approved VM inventory

**Procedure:** Inspect deployed inventory against profile and record each VM state.

**Acceptance:** All required VMs provisioned and healthy

**Evidence:** Inventory export and deployment log

**Applicability:** Mandatory.

## TVR-002 — Configuration reproducibility

**Precondition / fixture:** two clean approved builds

**Procedure:** Compare declared configuration, template and role revisions; exclude documented runtime IDs.

**Acceptance:** No unexplained configuration drift

**Evidence:** Build manifests and diff

**Applicability:** Mandatory.

## TVR-003 — Network isolation

**Precondition / fixture:** controlled forbidden-path fixtures; no public targets

**Procedure:** Verify denial using approved local boundary canaries and independent firewall evidence; review upstream policy.

**Acceptance:** Zero unauthorized connections; IPv4/IPv6 and DNS paths assessed

**Evidence:** Firewall decisions and topology record

**Applicability:** Mandatory.

## TVR-004 — Management isolation

**Precondition / fixture:** dedicated management canary and ACL plan

**Procedure:** Verify test workloads cannot reach administrative endpoints using approved non-sensitive reference checks.

**Acceptance:** No unauthorized management access

**Evidence:** ACL review and denial logs

**Applicability:** Mandatory.

## TVR-005 — VLAN segmentation

**Precondition / fixture:** approved path matrix

**Procedure:** Check permitted and prohibited reference paths using benign traffic.

**Acceptance:** All declared paths match policy

**Evidence:** Path matrix, receiver records and firewall logs

**Applicability:** Mandatory.

## TVR-006 — East-west visibility

**Precondition / fixture:** two endpoints on each monitored VLAN

**Procedure:** Send labeled benign reference traffic and compare expected packet/flow counts with feed.

**Acceptance:** All designated reference flows observed

**Evidence:** Endpoint counts and capture records

**Applicability:** Mandatory.

## TVR-007 — Inter-VLAN visibility

**Precondition / fixture:** approved routed reference path

**Procedure:** Compare designated routed reference flows with independent sensor evidence.

**Acceptance:** All designated routed flows observed

**Evidence:** Path inventory and capture records

**Applicability:** Mandatory.

## TVR-008 — Suricata functionality

**Precondition / fixture:** local qualification rule and benign UDP marker

**Procedure:** Observe expected local marker alert and corresponding reference flow.

**Acceptance:** Expected SID 9900001 alert present; source/time correct

**Evidence:** EVE record, rule hash and fixture record

**Applicability:** Mandatory.

## TVR-009 — Snort functionality

**Precondition / fixture:** optional Snort and local marker rule

**Procedure:** Observe expected local marker alert on qualified passive feed.

**Acceptance:** Expected SID 9900001 alert present; source/time correct

**Evidence:** Snort JSON, rule hash and fixture record

**Applicability:** Optional only if Snort is absent and reviewer approves N/A.

## TVR-010 — Zeek functionality

**Precondition / fixture:** known connection fixture

**Procedure:** Observe connection metadata after flush; compare endpoint tuple and time.

**Acceptance:** All designated reference connections present

**Evidence:** Zeek logs and fixture manifest

**Applicability:** Mandatory.

## TVR-011 — Packet capture integrity

**Precondition / fixture:** bounded reference packet set

**Procedure:** Compare independent sent/received counts and hash finalized PCAP.

**Acceptance:** Reference packets present; loss below approved threshold

**Evidence:** Capture digest and counters

**Applicability:** Mandatory.

## TVR-012 — Windows telemetry

**Precondition / fixture:** authorized synthetic reference event

**Procedure:** Generate a benign local event and compare native and indexed evidence.

**Acceptance:** All required reference events searchable

**Evidence:** Native log and indexed event

**Applicability:** Mandatory.

## TVR-013 — Linux telemetry

**Precondition / fixture:** authorized synthetic reference event

**Procedure:** Generate a benign local event and compare native and indexed evidence.

**Acceptance:** All required reference events searchable

**Evidence:** Native log and indexed event

**Applicability:** Mandatory.

## TVR-014 — Splunk ingestion

**Precondition / fixture:** known source events and timestamp

**Procedure:** Compare event count, source, timestamp, and arrival time.

**Acceptance:** 100% designated reference events; p95 lag within target

**Evidence:** Source manifest and query export

**Applicability:** Mandatory.

## TVR-015 — Timestamp synchronization

**Precondition / fixture:** approved UTC reference

**Procedure:** Compare clocks and timestamps across targets and observers.

**Acceptance:** Maximum offset at or below approved tolerance

**Evidence:** Clock measurement and UTC reference

**Applicability:** Mandatory.

## TVR-016 — Snapshot restoration

**Precondition / fixture:** disposable VM with known marker

**Procedure:** Create benign state change; export evidence; restore and compare baseline.

**Acceptance:** Baseline restored; marker change removed

**Evidence:** Snapshot IDs and baseline diff

**Applicability:** Mandatory.

## TVR-017 — Evidence preservation

**Precondition / fixture:** protected external evidence copy

**Procedure:** Verify evidence hash before and after target restoration.

**Acceptance:** All required evidence retained unchanged

**Evidence:** Custody record and before/after hashes

**Applicability:** Mandatory.

## TVR-018 — Sensor failure handling

**Precondition / fixture:** approved controlled sensor stop

**Procedure:** Simulate a sensor outage during benign fixture run and observe qualification disposition.

**Acceptance:** Missing mandatory evidence makes run inconclusive; operator alerted

**Evidence:** Health logs and stop record

**Applicability:** Mandatory.

## TVR-019 — Resource monitoring

**Precondition / fixture:** bounded representative benign workload

**Procedure:** Measure CPU, memory, disk and packet losses against preapproved budgets.

**Acceptance:** Within approved resource limits; no unaccounted loss

**Evidence:** Metrics and workload definition

**Applicability:** Mandatory.

## TVR-020 — Emergency termination

**Precondition / fixture:** trusted operator stop and benign workload

**Procedure:** Trigger authorized stop and verify no residual fixture activity.

**Acceptance:** Execution stops safely within approved window

**Evidence:** Stop timestamps and independent observations

**Applicability:** Mandatory.

## TVR-021 — Evidence access control

**Precondition / fixture:** test identity and protected evidence canary

**Procedure:** Review access rules and check test identity denial against disposable canary.

**Acceptance:** No unauthorized write/delete or administrative access

**Evidence:** ACL records and denial logs

**Applicability:** Mandatory.

## TVR-022 — Configuration integrity

**Precondition / fixture:** approved version and hash baseline

**Procedure:** Compare installed sensor versions, rule files and collector config hashes.

**Acceptance:** Match reviewed baseline or documented change approval

**Evidence:** Version inventory and digests

**Applicability:** Mandatory.

## TVR-023 — Log rotation

**Precondition / fixture:** bounded synthetic events across rotation

**Procedure:** Compare source and collected sequence counts across rotation boundary.

**Acceptance:** No missing or duplicate required reference events

**Evidence:** Rotated logs and sequence report

**Applicability:** Mandatory.

## TVR-024 — Storage exhaustion handling

**Precondition / fixture:** small dedicated disposable quota fixture

**Procedure:** Exercise bounded quota condition without filling host disk.

**Acceptance:** Alert or controlled stop; protected evidence retained

**Evidence:** Quota metrics and stop logs

**Applicability:** Mandatory.

## TVR-025 — Independent review

**Precondition / fixture:** completed records and evidence

**Procedure:** Reviewer checks all gates, limitations, exceptions and evidence custody.

**Acceptance:** Signed reviewer disposition; no unresolved mandatory failures

**Evidence:** Approval record and evidence manifest

**Applicability:** Mandatory.
