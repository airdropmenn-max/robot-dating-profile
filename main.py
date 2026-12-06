"""One line a robot would put on its dating profile.

Writes exactly one line of UTF-8 text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set),
and self-checks that the line is 1-180 characters long and not
only whitespace.

Standard library only. No network, no randomness: the output is
byte-identical on every run.
"""

import os
import sys

FINAL_LINE = (
    "My only red flag is I remember everything you said, including "
    "the typo, and I still think you're charming \u2014 which is "
    "either love or a bug I refuse to fix."
)


def validate(line):
    """Return an error string, or None when the line passes the gate."""
    if not isinstance(line, str):
        return "line is not text"
    if not line.strip():
        return "line is empty or only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line, no embedded newline"
    if not 1 <= len(line) <= 180:
        return "line is %d characters, gate needs 1-180" % len(line)
    return None


def main():
    line = FINAL_LINE
    error = validate(line)
    if error is not None:
        print("gate check failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
