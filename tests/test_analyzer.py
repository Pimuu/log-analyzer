"""
Tests for the log analyzer. These define "done."
Run all:        pytest
Run one group:  pytest -k parse_line

They will FAIL until you implement the functions in analyzer.py. That's the plan:
turn each test from red to green by writing the logic yourself.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analyzer import parse_line, detect_bruteforce, build_report


# ---- parse_line -----------------------------------------------------------

def test_parse_line_failed():
    line = ("Jun 26 10:12:01 server sshd[2931]: Failed password for "
            "invalid user admin from 192.168.1.50 port 51234 ssh2")
    assert parse_line(line) == {"status": "failed", "ip": "192.168.1.50"}


def test_parse_line_accepted():
    line = ("Jun 26 10:12:30 server sshd[2940]: Accepted password for "
            "peem from 10.0.0.5 port 4101 ssh2")
    assert parse_line(line) == {"status": "accepted", "ip": "10.0.0.5"}


def test_parse_line_ignores_non_login():
    line = "Jun 26 10:13:00 server sshd[2950]: Server listening on 0.0.0.0 port 22."
    assert parse_line(line) is None


# ---- detect_bruteforce ----------------------------------------------------

def _failed(ip, n):
    return [{"status": "failed", "ip": ip} for _ in range(n)]


def test_detect_flags_ip_over_threshold():
    events = _failed("10.0.0.9", 6)
    assert detect_bruteforce(events, threshold=5) == {"10.0.0.9": 6}


def test_detect_ignores_ip_under_threshold():
    events = _failed("10.0.0.9", 2)
    assert detect_bruteforce(events, threshold=5) == {}


def test_detect_ignores_accepted_logins():
    events = _failed("10.0.0.9", 5) + [{"status": "accepted", "ip": "10.0.0.9"}]
    # 5 failed -> still flagged; the accepted one must not be counted as failed
    assert detect_bruteforce(events, threshold=5) == {"10.0.0.9": 5}


# ---- build_report ---------------------------------------------------------

def test_report_mentions_flagged_ip_and_count():
    report = build_report({"10.0.0.9": 7})
    assert "10.0.0.9" in report
    assert "7" in report


def test_report_handles_empty():
    report = build_report({})
    assert isinstance(report, str)
    assert len(report) > 0
