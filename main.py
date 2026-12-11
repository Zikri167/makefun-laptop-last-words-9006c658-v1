#!/usr/bin/env python3
"""Entry program: write one dying-laptop line to /output/entry.txt."""

import os

ENTRY = "1% left, screen flickering. Truth: half those crashes were just me taking a nap."


def validate_entry(line: str) -> str:
    # The judge reads one physical line, so reject any embedded break early.
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= 120:
        raise ValueError(f"entry length {len(cleaned)} outside 1-120")
    return cleaned


def main() -> None:
    line = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
