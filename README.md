# The 06:00 Desk — A Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yuyan5319-crypto/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yuyan5319-crypto/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research
and alerting: 5 named data sources, a 0–100 weighted score, 5 Telegram
alert rules, and a fail-safe that freezes new flags instead of guessing.

## What it is

`main.py` writes one 564-character formula to `/output/entry.txt`. The
formula is the whole entry: a numbered daily routine a quantitative research
desk could put into production with the least rework.

## The formula, in brief

1. **PULL (06:00 UTC daily)** — Birdeye price/volume, Helius on-chain
   (new mints, whale wallets), DexScreener pairs, LunarCrush sentiment,
   Coinglass funding.
2. **SCORE 0–100** — momentum 30, volume 25, whale flow 25, sentiment 20;
   flag tokens at 70+. Sentiment-only spikes are ignored: a story with no
   volume or whale confirmation is noise, not a signal.
3. **CONTEXT** — SOL/BTC ratio, BTC dominance, SOL funding above
   0.05%/8h means caution. If SOL moves more than 8% in an hour, the loop
   switches from daily to every 15 minutes — the same routine survives a
   quiet Sunday and a violent one.
4. **ALERT (Telegram)** — only new flags or a score jump of 15+; dedup by
   token + 24h window; max 5 alerts a day; quiet hours 00:00–06:00 UTC
   unless SOL is moving more than 8%/1h.
5. **FAIL-SAFE** — any feed stale over 15 minutes: retry 3 times, then
   send a `DATA GAP` alert and freeze new flags. Every decision is logged
   to SQLite, so any alert can be traced back to its inputs.

## Why it holds up

- **Named sources, named tools, real thresholds** — nothing in the
  formula needs to be guessed to build it: every input has a provider,
  every decision has a number.
- **Noise has a definition** — sentiment without volume or whale flow is
  explicitly discarded, instead of alerting on every loud tweet.
- **Alerting is designed, not bolted on** — routing (Telegram), dedup
  (token + 24h), a daily cap (5), and quiet hours are all in the formula.
- **It fails loudly** — stale data produces a `DATA GAP` alert and a
  freeze, never a silent gap or a flag built on yesterday's numbers.

## Run it

```sh
python3 main.py        # writes /output/entry.txt (564 chars, UTF-8)
```

## Files

- `main.py` — the entrypoint; writes the formula to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim for the make.fun account