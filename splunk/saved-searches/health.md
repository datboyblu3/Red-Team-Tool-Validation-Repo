# Health searches (examples)

Run over the actual qualification time window. Missing results are not a pass. `spath` expects structured JSON events. Verify timestamps before relying on latency.

```spl
index=rttav_suricata | spath | stats count by event_type
```

```spl
index=rttav_suricata | spath | search event_type=stats
| table _time host stats.capture.kernel_packets stats.capture.kernel_drops
```

Inspect cumulative counter deltas per sensor/boot, rather than comparing unrelated maxima. Compare with independent packet counts.

```spl
index=rttav_* | eval lag=_indextime-_time | stats count perc95(lag) AS p95_seconds by index host
```

```spl
index=rttav_suricata | spath | search alert.signature_id=9900001
| table _time host src_ip dest_ip alert.signature
```

Qualify the local field mapping and event count using the synthetic marker fixture. Do not interpret missing alerts as proof of security or tool effectiveness.
