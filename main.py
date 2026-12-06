"""Capped-bounce Bitcoin call for the 8 December 2026 00:00 UTC mark."""

PARTS = [
    "$45,420 at 00:00 UTC on 8 December 2026: after quantum-fear liquidations ",
    "cut BTC 27% in a week to a $40,833 low, flushed leverage lets short ",
    "covering reclaim $45,000, but Monday spot-ETF selling caps the bounce ",
    "near +3% from $44,200.",
]


def build_entry() -> str:
    # Driver fits size: flushed leverage bounces, ETF selling caps it near +3%.
    entry = "".join(PARTS)
    if len(entry) > 280 or not entry.strip():
        raise SystemExit("entry outside 1-280 character gate")
    return entry


if __name__ == "__main__":
    from pathlib import Path

    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry(), encoding="utf-8")
