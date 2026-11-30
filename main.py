"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one dating-app bio line, in the robot vacuum's own voice, to
/output/entry.txt. Deterministic, stdlib only, no network access.
"""

import os

ENTRY_LINE = (
    "Cat rides me around the living room every evening. "
    "I'm not proud of it. "
    "I'm just saying: I already come with a passenger."
)


def validate_entry_line(line):
    """Return the entry line after stripping a trailing newline.

    Enforces the competition rule: 1 to 160 characters, not only
    whitespace. Raises ValueError on any violation.
    """
    cleaned = line.rstrip("\n")
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(
            "entry line must be 1-160 characters, got %d" % len(cleaned)
        )
    if not cleaned.strip():
        raise ValueError("entry line must not be only whitespace")
    return cleaned


def main():
    line = validate_entry_line(ENTRY_LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
