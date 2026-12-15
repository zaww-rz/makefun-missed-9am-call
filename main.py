"""Confident Update to Three Strangers in Ohio.

One-line entry for the make.fun bounty "Missed the 9 AM Call?
Best One-Line Excuse Wins". The program writes the single entry
line to /output/entry.txt, as the bounty rules require.
"""

from pathlib import Path

LINE = (
    "Sorry I missed the 9 a.m. call — I joined the wrong invite "
    "and gave a confident update to three strangers in Ohio."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
