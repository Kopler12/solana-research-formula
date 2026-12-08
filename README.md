# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Kopler12/solana-research-formula/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Kopler12/solana-research-formula/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A compact, production-ready daily workflow for researching the Solana
market with an AI pipeline — and for alerting on what actually matters.

## The idea

Most Solana research loops drown in noise: every new pair, every whale
wallet, every sentiment spike looks urgent at 3 a.m. This formula fixes
that with a short, ordered loop that runs once a day and only shouts when
several independent signals agree.

## How the loop works

1. **Pull** — Birdeye for price and volume, Helius webhooks for whale
   transfers over $100k, Dune for DEX volume and active wallets, and
   LunarCrush for sentiment.
2. **Score** — each token on its 24-hour move, volume above 2.5x its
   7-day median, and new-pair liquidity above $50k.
3. **Filter** — drop anything with under $200k liquidity or a RugCheck
   honeypot flag before it can ever raise an alert.
4. **Alert** — one Telegram message per mint plus signal per 6 hours
   (dedupe hash), with a single digest at 18:00 UTC.
5. **Fail safe** — on rate limits, back off 60 seconds, retry three
   times, then fall back to the cached snapshot and flag a DATA GAP.
   Never act on stale data.

Every run is logged to SQLite, and dead signals are pruned weekly, so
the loop survives a quiet Sunday as well as a violent Monday.

## Run it

```sh
python3 main.py   # writes the formula to /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
