"""
CLI entry point. Wires the pipeline together.

Usage:
    python main.py sample_auth.log

You implement run(). The argument plumbing is done for you so you can focus
on the logic. It should:
  1. read the file line by line
  2. parse_line each line, skipping None
  3. detect_bruteforce on the parsed events
  4. print build_report(...)
"""
import sys

from analyzer import parse_line, detect_bruteforce, build_report


def run(path):
    # TODO: implement the 4 steps described above using the imported functions.
    raise NotImplementedError("run is not implemented yet")


def main():
    if len(sys.argv) != 2:
        print("usage: python main.py <auth_log_file>")
        sys.exit(1)
    run(sys.argv[1])


if __name__ == "__main__":
    main()
