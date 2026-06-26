# Log Analyzer CLI

A small command-line tool that scans an SSH auth log and flags brute-force login attempts.

> Project 1 of my AI-Cyber portfolio. Built **by hand** to learn log parsing and detection from the ground up. (An optional AI-summary layer comes later.)

## What it does
Reads an auth log, counts failed SSH logins per IP, and reports any IP at or above a threshold (default 5) as a likely brute-force source.

## Run it
```bash
python main.py sample_auth.log
```

## Develop it (test-driven)
The logic lives in `analyzer.py` as stubs. Tests define what "done" means.

```bash
pip install pytest
pytest            # all tests — red until you implement the functions
pytest -k parse_line   # work one function at a time
```

Implement in this order: `parse_line` → `detect_bruteforce` → `build_report` → `run` (in `main.py`). Make the tests go green one by one.

See `SPEC.md` for the full design and the detection rule.

## Layout
```
log-analyzer/
├── analyzer.py        # core logic (you implement)
├── main.py            # CLI entry point (you implement run())
├── sample_auth.log    # test data — one noisy IP to catch
├── SPEC.md            # design spec — read first
└── tests/
    └── test_analyzer.py
```
