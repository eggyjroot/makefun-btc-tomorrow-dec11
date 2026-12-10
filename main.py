#!/usr/bin/env python3
"""BTC Tomorrow entry: one exact BTC/USD close call for tomorrow.

Writes a single sentence (at most 160 characters) to /output/entry.txt:
an exact closing price for tomorrow plus the catalyst that gets it
there. The call was built from public market data checked on
10 Dec 2026 (see METHOD.md). Deterministic: the text is fixed in this
file, so every run writes identical bytes.
"""
from pathlib import Path

ENTRY = (
    "BTC closes Fri $46,350, wicks $45,438: $3.07B 08:00 expiry, "
    "gamma flushes $209M longs; $58.7M wall catches, buy-back "
    "bounces, Cook 19:15 caps; dead >$49,123 1H."
)

GATE_MIN = 1
GATE_MAX = 160


def main():
    # The sealed scorer accepts UTF-8 text of 1 to 160 characters that
    # is not only whitespace; refuse anything outside the gate so a
    # future edit of ENTRY cannot silently produce an invalid entry.
    if not GATE_MIN <= len(ENTRY) <= GATE_MAX or not ENTRY.strip():
        raise SystemExit(f"entry outside gate: {len(ENTRY)} chars")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
