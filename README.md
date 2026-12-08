# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/gunawanp-ux/solana-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/gunawanp-ux/solana-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty **The Daily Solana Research Formula** — a
practical AI workflow formula that automates daily Solana market research
and alerting.

## The formula

A daily loop that runs at 06:00 UTC and names every source, tool and
threshold it uses: price and funding from Binance WS and CoinGecko, DEX
volume and TVL from DefiLlama, on-chain flows from Helius and Solscan,
sentiment from LunarCrush and X. Tokens are scored 0–100 (momentum 40%,
volume/TVL delta 30%, whale flow 20%, sentiment 10%) and flagged only at
score ≥ 70 with 24h volume up ≥ 50%. Alerts go out via Telegram, with
PagerDuty for score ≥ 85 and an email digest for the rest, deduplicated
per (token, signal) with a 6-hour cooldown and a 3-per-day cap. The loop
survives real-world failure: rate limits back off exponentially, the last
good snapshot is cached, a missing feed raises a DATA GAP alert and halts
trading signals instead of skipping silently, and a $5/day cost cap plus
SQLite run logs keep it auditable.

## Run

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

## License

MIT — see [LICENSE](LICENSE).
