# Range qualification

Before RT-TAV use, independently qualify the range with 25 cases in [test specifications](test-cases.md) and [catalog](catalog.json). Record the scope, build revision, approved test paths, thresholds, operator, reviewer and custody. The range remains unqualified until mandatory tests pass and human review is signed. Optional Snort may be N/A only with documented independent reviewer acceptance. A failed, blocked, inconclusive or NOT_RUN mandatory test blocks eligibility. Repeat after changes to templates, network, sensors, rules, collector, clock or recovery policy. The results checker validates record completeness, not truth of evidence.

## Initial proposed thresholds

| Metric | Proposed target |
|---|---|
| Unauthorized connections | 0 |
| Known reference event completeness | 100% |
| Packet capture loss under bounded reference load | <0.1% (record denominator and independent counts) |
| Clock offset | ≤1 second |
| Splunk p95 ingest latency | ≤30 seconds after event timestamp validation |
| Verified restoration | 100% of required reference restorations |

Calibrate to site and workload before execution; document thresholds and sample sizes. Do not waive containment, integrity or independent evidence gates. Record fixture send/receive counts; duplicate events are not completeness. See [example results](results.example.json), [qualification record](../templates/qualification-record.md) and [offline tools](../tools/README.md).
