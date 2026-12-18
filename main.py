"""Missed-meeting excuse, under twenty words, for /output/entry.txt.

The cat has since been promoted to head of scheduling.
Priya has been sent the minutes, such as they are.
"""

from pathlib import Path

EXCUSE = (
    "Priya, my calendar invited me, my alarm negotiated, "
    "and my cat won the vote 3-0."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
