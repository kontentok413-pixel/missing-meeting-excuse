"""make.fun entry for "The Funniest Excuse for Missing a Meeting".

Joke design:
    Mechanism: calendar self-sabotage (best-laid organization backfiring).
    Setup builds immediate credibility with a boss ("color-coded our meeting
    bright red so I couldn't miss it"), then lands a dry, one-word twist at
    the very end ("canceled")—a relatable brain glitch that explains complete
    amnesia without tired clichés like traffic, alarms, or broken Wi-Fi.
"""

import os
from pathlib import Path

EXCUSE = (
    "I color-coded our meeting bright red so I couldn't miss it, "
    "then assumed red meant canceled."
)


def validate_entry(text: str) -> str:
    """Validate single-line, 1-150 character, and <=20 word constraints."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if not (1 <= len(text) <= 150):
        raise ValueError(f"Entry must be 1-150 characters, got {len(text)}.")
    words = text.split()
    if not (1 <= len(words) <= 20):
        raise ValueError(f"Entry must be 1-20 words, got {len(words)}.")
    return text


def main() -> None:
    line = validate_entry(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
