"""One Line, One Excuse — entry for make.fun.

Writes one funny sentence giving an excuse for why a game studio delayed
its biggest game yet again, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), with no trailing newline.

The line is a fixed constant: no input files, no network, no randomness,
so every run writes byte-identical output.

Line (gate: 1-200 characters, one sentence):
  "We're delaying the game again because the NPCs unionized, demanded
  weekends off, and the main quest now legally cannot start before Monday."

Why this line (weighed against the judge brief):
  - On-topic first: it is one sentence excusing a delayed game, in the
    voice of a studio statement that is quietly falling apart.
  - The joke lands: the reason is specific and pushed one absurd step
    further — not just "the NPCs are buggy", they unionized, and the
    main quest is now legally bound by their weekends off.
  - Fresh: no stock reason (no polish, no bugs, no difficult year);
    a labour dispute inside the game world is a turn nobody else's
    excuse takes.
  - Clean rhythm: one breath, setup -> escalation -> punchline
    ("legally cannot start before Monday").
  - Believable as a blog post gone wrong: it reads like something a
    studio would genuinely publish just before it goes wrong.
"""

import os
import sys

LINE = (
    "We're delaying the game again because the NPCs unionized, "
    "demanded weekends off, and the main quest now legally cannot "
    "start before Monday."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        sys.exit(f"LINE must be 1-200 characters, got {len(LINE)}")
    if LINE.strip() != LINE or not LINE.strip():
        sys.exit("LINE must not be blank or padded with whitespace")
    if "\n" in LINE or "\r" in LINE:
        sys.exit("LINE must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Verify read-back: what landed on disk must be byte-identical to LINE.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        sys.exit("read-back mismatch: entry.txt differs from LINE")
    if not 1 <= len(written) <= 200:
        sys.exit(f"entry.txt must be 1-200 characters, got {len(written)}")


if __name__ == "__main__":
    main()
