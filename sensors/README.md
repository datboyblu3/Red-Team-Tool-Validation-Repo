# Passive network sensors

Begin with Suricata, Zeek and bounded PCAP; introduce Snort 3 as an optional second signature engine. Use the same authorized reference packet feed for each sensor and compare capture completeness, not alert silence. Install approved packages through trusted staging. Record version, package hashes, rule revision, monitored interfaces, log path, clock offset and rotation policy. Pin a known-good release instead of using moving tags. No inline blocking in v0.1.

- [Suricata](suricata/README.md)
- [Zeek](zeek/README.md)
- [Snort 3](snort3/README.md)
- [PCAP](pcap/README.md)

All snippets require merging with vendor configuration and local validation. Do not replace a full vendor configuration with a fragment. No automatic roles are shipped in v0.1; installation recipes are deferred until tested against a pinned platform.
