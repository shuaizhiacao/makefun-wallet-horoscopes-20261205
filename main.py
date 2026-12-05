#!/usr/bin/env python3
"""Write a next-week horoscope for a crypto wallet."""

from pathlib import Path

ENTRY = (
    "Next week your wallet charts a bullish cusp — "
    "until you refresh and the stars are red candles."
)

def main() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
