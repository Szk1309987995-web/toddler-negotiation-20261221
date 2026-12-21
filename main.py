"""Toddler's One-Line Negotiation.

Writes a single funny one-line negotiation from a toddler to a parent
to /output/entry.txt (MAKEFUN_OUTPUT_DIR, default /output).
Gate: UTF-8 text of 1-120 characters, not only white space, one line.
The line below is 98 characters, one line.
"""

import os

LINE = (
    "Mommy, if I go to bed now, the monsters will think I'm scared, "
    "so I have to stay up and guard you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()
    # Self-check against the competition gate and the task text:
    # UTF-8 text of 1-120 characters, a single line, not only white space.
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)}-char line to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
