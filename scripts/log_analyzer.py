#!/usr/bin/env python3
"""
Simple security log analyzer.

Reads a text log file and flags repeated failed-login style events by source
or username. This is intentionally small and readable for portfolio review.

Usage:
    python scripts/log_analyzer.py scripts/sample_auth.txt
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path


FAILED_PATTERNS = [
    re.compile(r"failed password", re.IGNORECASE),
    re.compile(r"failed login", re.IGNORECASE),
    re.compile(r"authentication failure", re.IGNORECASE),
    re.compile(r"invalid user", re.IGNORECASE),
]

IP_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
USER_PATTERNS = [
    re.compile(r"user(?:name)?[=: ]+([A-Za-z0-9._-]+)", re.IGNORECASE),
    re.compile(r"invalid user ([A-Za-z0-9._-]+)", re.IGNORECASE),
    re.compile(r"for ([A-Za-z0-9._-]+) from", re.IGNORECASE),
]


def is_failed_login(line: str) -> bool:
    return any(pattern.search(line) for pattern in FAILED_PATTERNS)


def extract_ip(line: str) -> str:
    match = IP_PATTERN.search(line)
    return match.group(0) if match else "unknown"


def extract_user(line: str) -> str:
    for pattern in USER_PATTERNS:
        match = pattern.search(line)
        if match:
            return match.group(1)
    return "unknown"


def analyze_log(path: Path) -> None:
    failed_lines = []
    source_counts: Counter[str] = Counter()
    user_counts: Counter[str] = Counter()

    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not is_failed_login(line):
            continue

        failed_lines.append(line)
        source_counts[extract_ip(line)] += 1
        user_counts[extract_user(line)] += 1

    print(f"Analyzed file: {path}")
    print(f"Failed-login style events: {len(failed_lines)}")
    print()

    print("Top source IPs:")
    for source, count in source_counts.most_common(10):
        print(f"  {source}: {count}")

    print()
    print("Top usernames:")
    for user, count in user_counts.most_common(10):
        print(f"  {user}: {count}")

    print()
    print("Suggested triage questions:")
    print("- Are the source IPs expected for this environment?")
    print("- Are multiple usernames targeted from one source?")
    print("- Did any successful login occur after the failures?")
    print("- Should the source be blocked or escalated for review?")


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/log_analyzer.py <log_file>")
        return 1

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        return 1

    analyze_log(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
