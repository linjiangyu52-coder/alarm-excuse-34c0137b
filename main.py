"""The Only Morning You Liked Me.

Writes one line, in the alarm clock's own guilty voice, to
/output/entry.txt: its excuse for not waking you.
"""

import os

LINE = (
    "Sorry, I rang at 7:00 in your dream, where you were up, dressed, and "
    "thanking me; I couldn't wake you from the only morning in three years "
    "you liked me."
)


def check(line: str) -> str:
    """Enforce the competition gate: one English line, at most 160 chars."""
    assert line.strip(), "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 160, f"line is {len(line)} characters, over the 160 limit"
    assert "http" not in line.lower(), "links are not allowed"
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
