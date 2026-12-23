import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

COMMON_WEB_TLS_PORTS = {80, 443}
HIGH_BYTES_THRESHOLD = 1_000_000
REJECT_THRESHOLD = 3


def parse_flow_log(file_path: Path):
    events = []
    warnings = []
    with file_path.open("r", encoding="utf-8") as fh:
        for line_num, raw_line in enumerate(fh, start=1):
            line = raw_line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 8:
                warnings.append(f"Line {line_num}: malformed entry")
                continue
            ts, src_ip, dst_ip, _, dst_port_raw, proto, action, bytes_raw = parts[:8]
            try:
                dst_port = int(dst_port_raw)
                byte_count = int(bytes_raw)
            except ValueError:
                warnings.append(f"Line {line_num}: non-numeric port/bytes")
                continue
            events.append({
                "timestamp": ts,
                "src_ip": src_ip,
                "dst_ip": dst_ip,
                "dst_port": dst_port,
                "proto": proto,
                "action": action,
                "bytes": byte_count,
            })
    return events, warnings


def build_correlated_alerts(events):
    alerts = []
    reject_groups = defaultdict(list)

    for ev in events:
        if ev["action"] == "REJECT":
            reject_groups[ev["src_ip"]].append(ev)

        if (
            ev["action"] == "ACCEPT"
            and ev["bytes"] >= HIGH_BYTES_THRESHOLD
            and ev["dst_port"] not in COMMON_WEB_TLS_PORTS
        ):
            alerts.append({
                "priority": "P1-HIGH",
                "rule": "high_byte_unusual_port_egress",
                "src_ip": ev["src_ip"],
                "dst_ip": ev["dst_ip"],
                "dst_port": ev["dst_port"],
                "bytes": ev["bytes"],
                "hit_count": 1,
                "first_seen": ev["timestamp"],
                "last_seen": ev["timestamp"],
                "recommended_action": "Isolate/block egress to dst_ip and verify host processes/sockets",
            })

    for src_ip, hits in reject_groups.items():
        if len(hits) >= REJECT_THRESHOLD:
            ports = sorted({h["dst_port"] for h in hits})
            alerts.append({
                "priority": "P2-MED",
                "rule": "repeated_reject_probe",
                "src_ip": src_ip,
                "targeted_ports": ports,
                "hit_count": len(hits),
                "first_seen": hits[0]["timestamp"],
                "last_seen": hits[-1]["timestamp"],
                "recommended_action": "Confirm perimeter deny rule and watch for any subsequent ACCEPT",
            })

    priority_rank = {"P1-HIGH": 1, "P2-MED": 2}
    alerts.sort(key=lambda a: (priority_rank.get(a["priority"], 9), -a["hit_count"]))
    return alerts


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 correlate_alerts.py <path_to_flow_log>")
        sys.exit(1)

    log_path = Path(sys.argv[1])
    if not log_path.exists():
        print(f"[ERROR] File not found: {log_path}")
        sys.exit(1)

    events, warnings = parse_flow_log(log_path)
    alerts = build_correlated_alerts(events)

    report = {
        "source_file": str(log_path),
        "total_events": len(events),
        "parser_warnings": warnings,
        "alert_count": len(alerts),
        "alerts": alerts,
    }

    out_file = Path("triage_report.json")
    out_file.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Wrote {out_file} ({len(alerts)} correlated alerts, {len(warnings)} warnings)")
    for a in alerts:
        print(f"[{a['priority']}] {a['rule']} | src={a['src_ip']} | hits={a['hit_count']}")


if __name__ == "__main__":
    main()
