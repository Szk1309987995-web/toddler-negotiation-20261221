"""Toddler's One-Line Negotiation.

Writes a single funny one-line negotiation from a toddler to a parent
to /output/entry.txt (MAKEFUN_OUTPUT_DIR, default /output).
Gate: UTF-8 text of 1-120 characters, not only white space, one line.
The line below is 98 characters, one line.
"""

import os


def build_entry():
    """Assemble the one-line negotiation from its two clauses.

    The line is built here, not inlined at the write site, so the
    entrypoint's final content is composed and checked in two steps.
    """
    first = "Mommy, if I go to bed now, the monsters will think I'm scared, "
    second = "so I have to stay up and guard you."
    return (first + second).strip()


def validate(line):
    """Check the entry against the competition gate.

    UTF-8 text of 1-120 characters, not only white space, one line.
    """
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = validate(build_entry())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)}-char line to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
