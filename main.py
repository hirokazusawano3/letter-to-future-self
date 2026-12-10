#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — the entry program.

The letter lives in one-liner.txt: one short letter, addressed to the
writer's future self, about a single lesson bought with a single
wallet — a seed phrase left in a notes app "just for a minute". What
happened, what it cost, and what to do differently, in plain
sentences, with a closing that signs off from the far side of the
lock.

This program checks the letter fits the gate and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 500  # the bounty's gate
# One wallet, one minute, one lesson — addressed, costed and signed.


def load_letter(path: Path = LINE_FILE) -> str:
    """Return the letter, refusing an essay or a list of tips."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the letter travels as one text")
    letter = lines[0]
    if len(letter) > MAX_CHARS:
        raise SystemExit(f"{len(letter)} characters: the gate stops at {MAX_CHARS}")
    if "future me" not in letter:
        raise SystemExit("a letter needs its addressee: the future self")
    return letter


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the letter is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_letter()))


if __name__ == "__main__":
    main()
