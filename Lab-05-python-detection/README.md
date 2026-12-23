# Lab 05: Python & Detection Engineering

## Goal
Automate network flow-log triage with a Python detection script (`triage_flows.py`) that validates fields safely, flags high-risk traffic patterns, and applies queue triage, escalation, containment, root-cause, and shift-handover workflows.

## What I Built & Tested
- Built `triage_flows.py` to parse flow logs (`src_ip`, `dst_ip`, `dst_port`, `action`, `bytes`) and flag large `ACCEPT` transfers (`>= 1,000,000` bytes) on non-web/TLS ports (`!= 80, 443`) as `[P1-HIGH]` and repeated `REJECT` sources (`>= 3` attempts) as `[P2-MED]`.
- Tested on `flow_sample.log`, surfacing `[P1-HIGH]` for `10.0.1.45 -> 198.51.100.88` (port `4444`, `9850000` bytes) and `[P2-MED]` for `203.0.113.77` (`3` blocked attempts).

## Root Cause & Preventive Fix
- **Symptom / Parsing Edge Case:** Malformed log fields or non-numeric port/byte values (such as `"abc"` in `bytes`) can break numeric type casting if unhandled.
- **Root Cause:** Unvalidated or noisy log input entering an automated parser without defensive error handling.
- **Preventive Fix:** Wrap `int()` conversions in `try / except ValueError`, log `[WARN]` messages with line numbers, and skip malformed rows without aborting triage.

## Containment, Escalation & Shift Handover
- **Containment & Escalation:** Restrict egress to `198.51.100.88` or isolate `10.0.1.45` while preserving host/network evidence; escalate immediately if production workloads or `ACCEPT` hits on scanned ports appear.
- **Handover:** **Status:** Open (lab simulation) | **Key Findings:** `[P1-HIGH]` `10.0.1.45 -> 198.51.100.88` on port `4444` (`9850000` bytes); `[P2-MED]` `203.0.113.77` (`3` `REJECT`s) | **Next Action:** Inspect host processes/sockets on `10.0.1.45` and tune thresholds | **SLA Note:** Escalate immediately if production impact or new `ACCEPT` hits occur.
