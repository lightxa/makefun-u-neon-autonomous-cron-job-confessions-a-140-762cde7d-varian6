#!/usr/bin/env python3
"""Five-Star Matinee: a one-line cron confession entry."""
from dataclasses import dataclass
from pathlib import Path
MAX_LENGTH = 140
PRIMARY_OUTPUT = Path("/output/entry.txt")
@dataclass(frozen=True)
class Confession:
    text: str
    def validate(self) -> str:
        cleaned = self.text.strip()
        if not cleaned:
            raise ValueError("confession must not be empty")
        if "\n" in cleaned or "\r" in cleaned:
            raise ValueError("confession must be a single line")
        if len(cleaned) > MAX_LENGTH:
            raise ValueError("confession exceeds 140 characters")
        return cleaned
def build_confession() -> Confession:
    return Confession(
        "Sorry, I typed five stars for monthly; cron read a rave review "
        "and now performs every minute for one exhausted pager.")
def destination() -> Path:
    if PRIMARY_OUTPUT.parent.is_dir():
        return PRIMARY_OUTPUT
    return Path(__file__).resolve().parent / "entry.txt"
def main() -> None:
    line = build_confession().validate()
    destination().write_text(line + "\n", encoding="utf-8")
    print(line)
if __name__ == "__main__":
    main()
