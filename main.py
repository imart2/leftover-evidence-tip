"""Write one loading-screen tip for adult life to /output/entry.txt."""

import os

LINE = "Tip: Date your leftovers, so future you knows which container is dinner and which is evidence."


def validate(line: str) -> str:
    """Hold the line to the gate: 1-160 characters, one line, not blank."""
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    assert line.isascii(), "entry must be plain English ASCII"
    assert len(line.split()) <= 25, "tip must be at most 25 words"
    return line


def main() -> None:
    # The tip is the whole entry: one sentence, second person, fake-helpful.
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
