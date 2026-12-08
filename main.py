#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana research workflow formula to /output/entry.txt.
The formula itself is a fixed text: a practical, ordered AI workflow for
automating daily Solana market research and alerting, with named sources,
real thresholds, deduped alerting, and fail-safe behaviour.
"""

import os

ENTRY = (
    "SOLANA DAILY RESEARCH LOOP - 07:00 UTC. "
    "1) PULL: Birdeye price/volume, Helius webhooks for whale moves over "
    "$100k, Dune DEX volume and active wallets, LunarCrush sentiment. "
    "2) SCORE: 24h move, volume over 2.5x its 7-day median, new-pair "
    "liquidity over $50k. "
    "3) FILTER: skip if liquidity under $200k or RugCheck flags a honeypot. "
    "4) ALERT via Telegram: one message per mint plus signal per 6 hours "
    "(dedupe hash), digest at 18:00 UTC. "
    "5) FAIL-SAFE: on 429 back off 60s, retry 3 times, then cached snapshot "
    "and flag DATA GAP; never act on stale data. "
    "Log runs to SQLite; weekly prune dead signals."
)


def main() -> None:
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
