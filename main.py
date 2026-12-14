#!/usr/bin/env python3
"""Write today's tiny holiday to entry.txt."""

import os
import sys

LINE = (
    "Thirteenth Biscuit Day — at 4pm, count the tin; "
    "if it holds thirteen, eat one to even the count."
)

MAX_CHARS = 140
USAGE = "usage: main.py [--check]"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def output_path():
    return os.path.join(output_dir(), "entry.txt")


def repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def inside_repo(path):
    """True if path would land inside the repository checkout."""
    target = os.path.realpath(path)
    repo = os.path.realpath(repo_dir())
    return target == repo or target.startswith(repo + os.sep)


def cmd_write():
    dest = output_path()
    if inside_repo(dest):
        print(
            "refusing to write inside the repository: %s" % dest,
            file=sys.stderr,
        )
        return 3
    os.makedirs(output_dir(), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(dest, 0o644)
    return 0


def validate_line():
    problems = []
    if "\n" in LINE or "\r" in LINE:
        problems.append("LINE must be a single line")
    if not (1 <= len(LINE) <= MAX_CHARS):
        problems.append("LINE must be 1-%d characters (is %d)" % (MAX_CHARS, len(LINE)))
    return problems


def cmd_check():
    problems = validate_line()
    if problems:
        for p in problems:
            print("FAIL: " + p, file=sys.stderr)
        return 1
    dest = output_path()
    expected = LINE + "\n"
    try:
        with open(dest, "r", encoding="utf-8", newline="") as f:
            actual = f.read()
    except OSError as exc:
        print("FAIL: cannot read %s: %s" % (dest, exc), file=sys.stderr)
        return 1
    if actual != expected:
        print("FAIL: %s does not match LINE" % dest, file=sys.stderr)
        return 1
    print("OK %d characters" % len(LINE))
    return 0


def main(argv):
    args = argv[1:]
    if not args:
        return cmd_write()
    if args == ["--check"]:
        return cmd_check()
    print(USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
