"""Your umbrella broke in the rain: its one-sentence excuse.

Angle: the ribs did not fail, they held a meeting, voted to resign,
and left the owner holding the minutes.
"""

import os

# Final excuse: emergency meeting, unanimous vote, minutes left.
LINE = (
    "I didn't break; my ribs held an emergency meeting in that gust, "
    "voted unanimously to resign, and left you holding the minutes "
    "in the rain."
)
MAX_CHARS = 200


def render() -> str:
    """Return the excuse as a single sentence inside the cap."""
    line = " ".join(LINE.split())
    assert line.count(".") == 1, "one sentence only"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "minutes" in line, "the punchline must survive"
    return line


def destination() -> str:
    """Prefer /output for grading, fall back to ./output."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main() -> None:
    path = destination()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = render() + "\n"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
