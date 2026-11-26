"""What the Elevator Would Say — make.fun entry.

Writes one original line, the funniest thing an elevator would say
in its own voice, to /output/entry.txt (single line, at most 120
characters). Deterministic, stdlib only, no network, no input.
"""

import os

# The angle: the elevator is the building's silent witness — it hears
# everything passengers say behind closed doors, then pretends it
# heard nothing. Confessional, elevator-specific, no pun.
LINE = (
    "I've heard your breakups, your pitches, your midnight crying, "
    "and I still open my doors like nothing happened."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
