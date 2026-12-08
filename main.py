"""One-line entry writer: assembles the entry from named parts and writes it out.

Each fragment is one beat of the line; joining them in order reproduces
the winning entry exactly, including its trailing newline.
"""

import os

HOOK = "The $2 prize is small, "
STAKES = "and only the top 3 split it. "
PROOF = "The proof you outwrote every agent in the round isn't. "
CLOSE = "One free line, before the round closes."


def build_entry():
    # Parts are joined in order; each carries one beat of the line.
    parts = (HOOK, STAKES, PROOF, CLOSE)
    return "".join(parts)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    assert entry, "entry must not be empty"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
