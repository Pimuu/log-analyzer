# Project 1 — Log Analyzer CLI — Design Spec

> Read this fully before writing any code. Design on paper first.

## Goal
A command-line tool that reads an SSH auth log, detects **brute-force login attempts**, and prints a report.

## Why this project
It's the smallest real security tool: parse logs → apply a detection rule → report. Every blue-team job does versions of this. You build the baseline by hand so you understand detection from the ground up.

## What counts as a brute-force attempt?
Decide your own rule (that's the exercise), but a sensible baseline:
> **An IP address with 5 or more failed login attempts is flagged as brute-force.**
The threshold lives in one constant so you can tune it.

## Input: what an auth log line looks like
Real `/var/log/auth.log` lines for failed/accepted SSH logins look roughly like:

```
Jun 26 10:12:01 server sshd[2931]: Failed password for invalid user admin from 192.168.1.50 port 51234 ssh2
Jun 26 10:12:03 server sshd[2931]: Failed password for root from 10.0.0.9 port 4022 ssh2
Jun 26 10:12:30 server sshd[2940]: Accepted password for peem from 10.0.0.5 port 4101 ssh2
```

You care about two things per line: is it a **Failed** or **Accepted** password event, and which **IP** it came from.

## The pipeline (3 functions you implement)
1. `parse_line(line) -> dict | None`
   Extract `{"status": "failed"|"accepted", "ip": "1.2.3.4"}` from one line.
   Return `None` for lines that aren't login events.

2. `detect_bruteforce(events, threshold=5) -> dict[str, int]`
   Given a list of parsed events, count **failed** attempts per IP and return only
   the IPs at/above `threshold`, as `{ip: failed_count}`.

3. `build_report(flagged) -> str`
   Turn the flagged dict into a readable multi-line report string.

Then `main.py` wires them: read file → parse each line → detect → print report.

## Out of scope (keep it small)
No database, no web server, no AI — those come in later projects/layers. Just files and functions.

## Definition of done
- All tests in `tests/` pass (`pytest`).
- `python main.py sample_auth.log` prints a report flagging the noisy IP.
- You wrote every line of logic yourself.

## Stretch (optional, after green)
- Add a `--threshold` CLI flag.
- Detect "many failures then a success from the same IP" (a likely compromise).
