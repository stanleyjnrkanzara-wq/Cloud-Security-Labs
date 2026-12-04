# Lab 02: Shell Pipes, Output Redirection & Basic Bash Triage

## Goal
Chain Linux command-line tools using pipes (`|`), control output files safely with `>` and `>>`, and write a clean starter Bash triage script.

## What I Built & Tested
- **Log Pipeline:** Practiced chaining `grep`, `awk`, `sort`, `uniq -c`, and `head` to group and count repeated entries from log files.
- **Redirection Behavior:** Verified that `>` overwrites a file's contents while `>>` appends new lines to the end.
- **Starter Triage Script:** Built `quick_triage.sh` using a shebang (`#!/usr/bin/env bash`), variables, command substitution (`$(...)`), `chmod u+x`, and `./quick_triage.sh`.

## Mistake or Edge Case Caught
- **Variable assignment & expansion:** Caught that spaces around `=` in Bash break variable assignment (`VAR="value"` must have no spaces) and that a `$` prefix (`"$LOG_FILE"`) is required to read the variable's value rather than passing the literal word `LOG_FILE`.
- **Permission target (`u` vs. `o`):** Clarified using `chmod u+x` to grant execute permission to the file owner (`u`) rather than others (`o`).

## Why It Matters in Cloud / SOC Work
During incident triage on Linux cloud instances or bastion hosts, chaining small tools and saving outputs cleanly to a report file (`>>`) helps gather consistent evidence quickly without overwriting earlier findings.
