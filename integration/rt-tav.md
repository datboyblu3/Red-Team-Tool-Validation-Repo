# Interface with RT-TAV

RT-TAV owns tool registration, authorization, requirements, test design, acceptance and operational approval. RT-TVR owns range identity, deployment, telemetry, evidence custody and qualification. Reference the range qualification record and build digest in every RT-TAV assessment; if scope or infrastructure changes, reassess the qualification.

| RT-TAV step | RT-TVR support |
|---|---|
| 01 Intake | Range/profile capability and asset record |
| 02 Risk | Boundary and qualification evidence |
| 03 Integrity | Protected artifact quarantine; version manifests |
| 04 Static | Disposable analysis host |
| 05 Dynamic | Independent endpoint/network observation |
| 06 Functional | Ground-truth reference fixture and evidence |
| 07 Operational | Representative isolated environment |
| 08 Safety | Stop, isolation, recovery and retention checks |
| 09 Approval | Evidence manifest and qualification review; approval remains RT-TAV responsibility |
| 10 Continuous | Change review and requalification |

Minimum handoff fields: RT-TAV assessment ID, tool artifact hash, RT-TVR range ID, profile revision, qualification ID, test ID, UTC run window, fixture ID, evidence IDs, applicable coverage limits, disposition. Never interpret successful qualification as approval of a tool.
