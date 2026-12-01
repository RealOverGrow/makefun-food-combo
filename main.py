"""Defend Your Weirdest Food Combo in One Line.

Writes a single original line defending a weird food combo
(fries dipped in soft-serve ice cream) to /output/entry.txt.
Stdlib only, no network, fully deterministic.
"""

import os


LINE = (
    "Fries dipped in soft-serve ice cream aren't weird: "
    "hot, salty crunch meeting cold, sweet cream is just "
    "flavor science doing its job."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("Wrote one line to", path)


if __name__ == "__main__":
    main()
