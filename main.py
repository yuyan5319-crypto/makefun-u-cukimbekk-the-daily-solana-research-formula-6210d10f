#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A practical AI workflow that automates daily Solana market research and
alerting. Run it once a day; it writes the formula text to /output/entry.txt.
"""

import os

FORMULA = (
    "06:00 UTC daily. 1) PULL: Birdeye price/volume, Helius on-chain "
    "(mints, whales), DexScreener pairs, LunarCrush sentiment, Coinglass "
    "funding. 2) SCORE 0-100: momentum 30, volume 25, whale flow 25, "
    "sentiment 20; flag >=70, ignore sentiment-only spikes. 3) CONTEXT: "
    "SOL/BTC ratio, BTC dominance, SOL funding >0.05%/8h = caution; SOL "
    ">8%/1h switches loop to 15min. 4) ALERT: Telegram; new flags or jump "
    ">=15 only; dedup token+24h, max 5/day; quiet 00-06 UTC unless SOL "
    ">8%/1h. 5) FAIL-SAFE: feed stale >15min: retry 3x, alert DATA GAP, "
    "freeze flags; log all to SQLite."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {out_path}")


if __name__ == "__main__":
    main()
