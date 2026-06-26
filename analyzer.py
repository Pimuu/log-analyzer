"""
Log Analyzer — core logic.

You implement the three functions below. Each currently raises
NotImplementedError so the tests fail (red). Make them pass one at a time.

Order: parse_line -> detect_bruteforce -> build_report.
Run a single function's tests with, e.g.:  pytest -k parse_line
"""

# Tune this in ONE place. The spec suggests 5.
BRUTEFORCE_THRESHOLD = 5


def parse_line(line):
    """
    Parse ONE auth-log line.

    Return a dict like {"status": "failed", "ip": "192.168.1.50"}
      - status is "failed"   for 'Failed password ...'
      - status is "accepted" for 'Accepted password ...'
    Return None if the line is not a login event.

    Hint: look for the words "Failed"/"Accepted" and the token after "from".
    Consider Python's `str.split()` or the `re` module.
    """
    # TODO: write this yourself. Delete the line below when you start.
    raise NotImplementedError("parse_line is not implemented yet")


def detect_bruteforce(events, threshold=BRUTEFORCE_THRESHOLD):
    """
    `events` is a list of dicts from parse_line (None entries already removed).

    Count FAILED attempts per IP. Return a dict {ip: failed_count}
    containing only IPs whose failed_count >= threshold.

    Hint: a dict accumulator, or collections.Counter.
    """
    # TODO: write this yourself.
    raise NotImplementedError("detect_bruteforce is not implemented yet")


def build_report(flagged):
    """
    `flagged` is {ip: failed_count}. Return a human-readable report string.

    If nothing is flagged, return a clear "no brute-force detected" message.
    Otherwise list each IP and its count, ideally worst offender first.
    """
    # TODO: write this yourself.
    raise NotImplementedError("build_report is not implemented yet")
