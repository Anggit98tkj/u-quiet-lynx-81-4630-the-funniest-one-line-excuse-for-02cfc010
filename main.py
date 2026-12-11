"""Write one line: the funniest excuse for being late."""

from pathlib import Path

ENTRY = (
    "I got stuck in the lift with a man explaining his divorce "
    "floor by floor, and politeness made me miss my stop."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
