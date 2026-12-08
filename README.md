# RT-TVR — Red Team Tool Validation Range

**Version:** 0.1.0 · **Status:** Reference architecture / pilot-ready documentation; not a qualified deployment

> Reproducible environments. Independent observation. Verifiable evidence.

RT-TVR is the standalone infrastructure companion to **RT-TAV (Red Team Tool Assurance and Validation)**. It extends the Ludus Splunk Attack Range with passive network monitoring, isolated Windows and Linux fixtures, and protected evidence collection. RT-TAV defines what to validate; RT-TVR defines where validation occurs and how evidence is acquired. Neither requires the other repository to build its documentation.

## Architecture

```mermaid
flowchart TD
  M[Trusted management: Ludus / Proxmox] --> T[Disposable lab: VLAN 20]
  M --> A[Analysis / quarantine: VLAN 10]
  T -->|Approved test traffic only| T
  T -. Passive mirrored copies .-> N[Suricata / Zeek / optional Snort / PCAP]
  A -. Passive mirrored copies .-> N
  T -->|Restricted telemetry ingestion| S[Splunk: VLAN 30]
  N -->|Restricted telemetry ingestion| S
  S --> E[Protected evidence store outside target rollback]
  E --> R[RT-TAV assessment and independent review]
```

The diagram is a logical design, not a working virtual switch configuration. A sensor requires a qualified packet feed; VLAN membership alone does not guarantee visibility.

## Quick start

1. Review [security boundaries](architecture/security-boundaries.md), [topology](architecture/network-topology.md) and [hardware sizing](architecture/sizing.md).
2. Read [deployment runbook](ludus/README.md). Choose the [minimal](ludus/profiles/minimal.example.yml) or [enterprise](ludus/profiles/enterprise.example.yml) illustrative profile. Resolve placeholders, stage trusted software and confirm the network policy with an administrator before deployment.
3. Follow [sensor integration](sensors/README.md) and [Splunk integration](splunk/README.md). Configure protected capture feeds manually; no mirroring or sensor installation is automatically performed by these profiles.
4. Run [range qualification](qualification/README.md) using harmless reference traffic and synthetic endpoint events. Record evidence with [qualification record](templates/qualification-record.md).
5. Only after independent approval, use the range for separately authorized assessments under the [RT-TAV interface](integration/rt-tav.md). Requalify after meaningful infrastructure changes.

## Included in v0.1

- Two example Ludus VM/network profiles; explicit deny defaults and target/evidence lifecycle separation.
- Suricata, Zeek, optional Snort 3 and PCAP integration runbooks and configuration snippets.
- Splunk example indexes, disabled-by-default file inputs, search-time JSON extraction and health searches.
- 25 qualification tests, machine-readable catalog and results template.
- Synthetic offline telemetry fixtures, expected counts and a standard-library qualification checker with unit tests.
- Evidence manifest utility, threat model, deployment and recovery runbooks, RT-TAV mapping.

## Repository map

| Directory | Purpose |
|---|---|
| [architecture](architecture/overview.md) | Logical design, topology, boundaries and capacity |
| [ludus](ludus/README.md) | VM/network examples and provisioning workflow |
| [sensors](sensors/README.md) | Passive network telemetry and capture |
| [splunk](splunk/README.md) | Collection and observation examples |
| [qualification](qualification/README.md) | Acceptance gates and 25 test specifications |
| [fixtures](fixtures/README.md) | Benign synthetic telemetry for offline checks |
| [tools](tools/README.md) | Offline evidence and record checks |
| [templates](templates/README.md) | Operator and reviewer forms |
| [integration](integration/rt-tav.md) | RT-TAV interoperability |

## Offline verification

Requires Python 3.10+; no network access, elevated privileges or third-party Python dependencies needed for these checks.

```bash
python -m unittest discover -s tests -v
python tools/check_fixtures.py
python tools/check_qualification.py qualification/results.example.json
```

The last command intentionally returns a nonzero status because the example is NOT_RUN. A complete record is only eligible for human review; the checker cannot validate physical isolation or certify a range.

## Boundaries and release status

Only authorized, isolated, disposable assets and synthetic data are in scope. No executable offensive tools, public targets, default credentials, inline IPS, automated exploit scenarios or live infrastructure deployment are included. This is an independent project, not an official Splunk or Ludus distribution. Obtain required licenses and organizational approval before use. Licensing for original project material is pending owner review; do not assume a redistribution grant.

See [CHANGELOG](CHANGELOG.md), [roadmap](ROADMAP.md), [security policy](SECURITY.md) and [references](references/README.md).
