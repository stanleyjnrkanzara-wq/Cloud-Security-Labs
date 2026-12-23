# Lab 06: Alert Correlation, JSON Export & Suppression Rules

## Goal
Upgrade the Lab 05 Python flow-log detector (`correlate_alerts.py`) to deduplicate repeated `REJECT` probes, rank alerts by queue priority, export structured `triage_report.json`, and maintain all five operational habits.

## What I Built & Tested
- Built `correlate_alerts.py` to parse flow logs, separate `parser_warnings` from detections, correlate `REJECT` bursts by `src_ip` (`hit_count`, `targeted_ports`, `first_seen`, `last_seen`), and export JSON for PSA/RMM or SIEM ingestion.
- Verified priority ordering so `P1-HIGH` unusual-port egress surfaces ahead of `P2-MED` repeated `REJECT` activity.

## Root Cause & Preventive Fix
- **Symptom / Queue Noise:** Emitting one ticket per blocked probe floods RMM/PSA queues and obscures active high-risk egress; malformed rows can also pollute alert counts.
- **Root Cause:** Stateless, per-line alerting without grouping keys or separated data-quality telemetry.
- **Preventive Fix:** Group repeated `REJECT` events by source IP, store `parser_warnings` separately in JSON, and add cross-action `(src_ip, dst_port)` `REJECT` -> `ACCEPT` correlation.

## Containment, Escalation & Shift Handover
- **Containment & Escalation:** Restrict egress to suspicious `dst_ip` / isolate affected workload while retaining raw logs and `triage_report.json`; escalate immediately on `P1-HIGH` production hits or `REJECT` -> `ACCEPT` transitions.
- **Handover:** **Status:** Open (lab simulation) | **Key Findings:** Correlated JSON output generated (`P1-HIGH` egress + `P2-MED` probe burst) | **Next Action:** Add stateful `REJECT` -> `ACCEPT` transition rule and correlate with host sockets | **SLA Note:** Escalate immediately if production assets or `ACCEPT` hits on scanned ports occur.
-
