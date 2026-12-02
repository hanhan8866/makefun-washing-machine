"""Washing machine one-liner for the make.fun Mini.

Writes the machine's line to /output/entry.txt. Stdlib only; the output is
a fixed string, so every run writes the same bytes.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

# First person, smug throughout: the machine never loses socks, it curates them.
LINE = "I don't lose your socks. I keep the interesting ones as blackmail. The boring ones I return."


def entry_text() -> str:
    """Return the one-line entry exactly as it should be judged."""
    return LINE


def main() -> None:
    """Write the entry, creating the output directory first."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
