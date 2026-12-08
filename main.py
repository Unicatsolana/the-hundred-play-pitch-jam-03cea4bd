"""Write the four-line game pitch entry, deterministically."""

import sys
from pathlib import Path

LINES = (
    "Name: Pocket Volcano",
    "Hook: You farm a tiny volcano that erupts every ninety seconds, "
    "racing to sow seeds in warm ash before the next blast redraws "
    "your island.",
    "Core loop: In thirty seconds you dig three channels to steer "
    "lava, drop seeds behind a stone dam, then sprint harvesting "
    "glowing fruit as the crater rumbles.",
    "Why replay: Wind, eruption shape, seed hand and the scarred "
    "island you inherit change every run; new seeds, tools and fruit "
    "contracts make each ninety-second harvest a fresh gamble you can "
    "retry instantly.",
)


def main() -> None:
    text = "\n".join(LINES) + "\n"
    assert len(LINES) == 4
    labels = ("Name: ", "Hook: ", "Core loop: ", "Why replay: ")
    assert all(line.startswith(label) for line, label in zip(LINES, labels))
    assert all(line.strip() and line.isascii() for line in LINES)
    assert 1 <= len(text) <= 800
    assert len(text.split()) <= 120
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
