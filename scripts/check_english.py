#!/usr/bin/env python3
"""Fail if Hebrew appears anywhere in the repo outside the allowed content paths.

Usage:
    python3 scripts/check_english.py                       # check file names and contents
    git log --format=%B | python3 scripts/check_english.py --stdin --label "commit messages"

Policy: docs/decisions/0002-english-only-repo.md. Standard library only, Python 3.9+.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

# Hebrew letters, points and presentation forms.
HEBREW = re.compile("[%s-%s%s-%s]" % (chr(0x0590), chr(0x05FF), chr(0xFB1D), chr(0xFB4F)))

# Folders whose *content* may be Hebrew because it is product content.
# File and folder names must still be English everywhere.
ALLOWED_CONTENT_PREFIXES = (
    "apps/agent/knowledge/",
    "apps/agent/src/event_agent/locales/",
    "apps/agent/tests/fixtures/",
    "apps/agent/evals/scenarios/",
    "apps/agent/evals/results/",
)
# README files inside allowed folders describe the folder, so they stay English.
ALWAYS_CHECKED_NAMES = ("README.md",)

MAX_REPORTS_PER_FILE = 3


def repo_files(root: Path) -> list[str]:
    """Tracked files plus new, not-ignored files (so it also works before a commit)."""
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    ).stdout.decode("utf-8")
    return sorted({p for p in out.split("\0") if p})


def content_allowed(path: str) -> bool:
    if Path(path).name in ALWAYS_CHECKED_NAMES:
        return False
    return path.startswith(ALLOWED_CONTENT_PREFIXES)


def check_text(text: str, where: str) -> list[str]:
    problems = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        match = HEBREW.search(line)
        if match:
            problems.append(f"{where}:{lineno}:{match.start() + 1}: Hebrew text: {line.strip()[:80]}")
            if len(problems) >= MAX_REPORTS_PER_FILE:
                problems.append(f"{where}: ... more Hebrew in this file")
                break
    return problems


def check_repo(root: Path) -> list[str]:
    problems = []
    for path in repo_files(root):
        if HEBREW.search(path):
            problems.append(f"{path}: Hebrew in a file or folder name")
        if content_allowed(path):
            continue
        full = root / path
        if not full.is_file():
            continue
        try:
            text = full.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binary or unreadable: nothing to check
        problems.extend(check_text(text, path))
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--stdin", action="store_true", help="check text from stdin instead of files")
    parser.add_argument("--label", default="stdin", help="name used in messages for --stdin")
    args = parser.parse_args()

    if args.stdin:
        problems = check_text(sys.stdin.read(), args.label)
    else:
        root = Path(__file__).resolve().parent.parent
        problems = check_repo(root)

    if problems:
        print("English check failed. Hebrew is allowed only in:", file=sys.stderr)
        for prefix in ALLOWED_CONTENT_PREFIXES:
            print(f"  - {prefix}", file=sys.stderr)
        print("", file=sys.stderr)
        for problem in problems:
            print(problem)
        return 1

    print("English check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
