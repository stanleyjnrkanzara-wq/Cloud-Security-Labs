# Lab 01: Linux Filesystem, Permissions & Log Triage Basics

## What This Lab Is About
Building calm, reliable command-line muscle memory on Linux—navigating directories, checking user identity and file permissions, and reading log files without flooding the terminal.

## What I Built / Tested
- **Navigation & Identity:** Practiced `pwd`, `ls -la` (including hidden dot-files), `cd /var/log`, `whoami`, and `id`.
- **Permission Auditing:** Read `rwx` permission strings across **owner**, **group**, and **others** on sample files (`notes.txt`, `deploy.sh`).
- **Log Inspection:** Used `tail -n 15 auth.log` and `grep -i "failed" auth.log` to inspect recent entries and filter authentication failures.

## What Broke / Tricky Edge Cases I Hit
- **Reading `r-x` accurately:** Caught that `r-x` on "others" grants both **read** and **execute**, not just execute—meaning world-readable scripts or configs can expose sensitive strings even without write access.
- **Placeholder syntax:** Reminded myself to replace `<file>` placeholders with actual filenames (`auth.log`) rather than typing angle brackets.

## Key Security Takeaway
If an unprivileged user can **write** to a script executed by `root`, that creates a **privilege escalation** risk because malicious lines added to the file can run as `root`. Conversely, overly broad **read** permissions can leak secrets sitting in files or scripts.

## Why It Matters in Cloud / SOC Work

Understanding Linux permissions and log locations helps an analyst investigate compromised accounts, identify suspicious access, and validate system configuration.
