# Lab 04: Network & Firewall / Flow Log Triage

## Goal
Build a practical approach to reading network flow/firewall logs, spotting suspicious connection patterns, and filtering traffic evidence with command-line tools.

## What I Practiced & Reviewed
- **Connection & Verdict Context:** Reviewed how source/destination IPs and ports, protocol (`TCP`/`UDP`), action (`ACCEPT` vs. `REJECT`/`DROP`), and byte counts help separate normal traffic from anomalies.
- **CLI Log Filtering:** Practiced combining `grep`, `awk` conditions (`$7 == "ACCEPT"`), `sort`, and `uniq -c` to group blocked sources and inspect ports/byte volumes.
- **Packet vs. Flow Perspective:** Clarified when summary flow/firewall logs are enough versus when packet-level tools (`tcpdump` / Wireshark) are needed for deeper inspection.

## Nuances & Edge Cases Caught
- **Ephemeral vs. service ports:** Source ports are typically high dynamic ports (`> 1024`) tracking the client side of a session, while destination ports usually identify the target service (`22`, `80`, `443`, `3389`).
- **Condition-before-action in `awk`:** Putting `$7 == "ACCEPT"` ahead of `{ ... }` filters rows first so only matching lines are printed or processed.

## Why It Matters in Cloud / SOC Work
Host checks tell you what is happening on one machine, while flow and firewall logs show how that workload communicates across subnets and the internet—helping catch port scans, unauthorized listeners, or unusual outbound data movement early.
