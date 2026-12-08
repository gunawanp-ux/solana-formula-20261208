#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes the daily Solana research workflow formula to entry.txt.
The grader runs this program with MAKEFUN_OUTPUT_DIR set to the
output mount (or /output by default); the text is written with no
trailing newline so the gate counts exactly the formula's characters.
"""

import os

FORMULA = (
    "06:00 UTC cron runs research.py: 1) Pull SOL price/funding "
    "(Binance WS, CoinGecko), DEX volume/TVL (DefiLlama), on-chain "
    "flows (Helius, Solscan), sentiment (LunarCrush, X). 2) Score "
    "tokens 0-100: momentum 40%, vol/TVL delta 30%, whale flow 20%, "
    "sentiment 10%; flag score>=70 AND 24h vol +50%, skip <$1M vol. "
    "3) Alerts: "
    "Telegram; PagerDuty if score>=85; email digest otherwise; "
    "dedupe (token,signal) 6h cooldown, max 3/day/token. "
    "4) Guardrails: 429 -> backoff 3x, cache last snapshot; missing "
    "feed -> DATA GAP alert, halt signals, never skip silently; "
    "cost cap $5/day, log runs to SQLite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
