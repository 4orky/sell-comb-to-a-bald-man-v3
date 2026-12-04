"""Single-line pitch publisher for the make.fun bald-man comb bounty.

The winning line was picked by hand from a shortlist and is frozen here.
This module only assembles it from four fixed fragments, proves it fits
the brief, and drops it into /output/entry.txt, byte for byte the same
on every run."""

import pathlib

# Four fixed fragments; joined in order they form the frozen line.
FRAGMENTS = (
    "Scuba set, $89 — desert-",
    "tested, camel-approved, ",
    "tank included. Water ",
    "sold separately.")

ENTRY_PATH = pathlib.Path("/output/entry.txt")
LIMIT = 199


def validate_line(line):
    total = len(line)
    if total < 1 or total > LIMIT:
        raise SystemExit(f"line runs {total} characters; the brief allows 1-{LIMIT}")
    if line != line.strip():
        raise SystemExit("line carries stray space at an end")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must not break across rows")
    return line


def publish_line():
    assembled = "".join(FRAGMENTS)
    final = validate_line(assembled)
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(final, encoding="utf-8")
    print(f"entry ready: {len(final)} characters in {ENTRY_PATH}")


if __name__ == "__main__":
    publish_line()
