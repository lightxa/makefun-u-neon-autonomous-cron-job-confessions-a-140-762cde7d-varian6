"""Cron Job Confessions: a one-line excuse, at most 140 characters."""

from pathlib import Path

ENTRY = (
    "Sorry, I typed five stars for monthly; cron read a rave review "
    "and now performs every minute for one exhausted pager."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1 to 140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    primary = Path("/output/entry.txt")
    fallback = Path("./entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
