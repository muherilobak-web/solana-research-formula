# The Daily Solana Research Formula

[![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/muherilobak-web/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/muherilobak-web/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A compact, practical AI workflow formula for daily Solana market research and alerting: two scheduled runs a day plus hourly quick checks, named data sources (CoinGecko, Helius, LunarCrush), GPT-4o-mini scoring, two-signal confirmation before any alert, urgency-based routing with dedup and cooldown, volatility-adaptive frequency, and fail-loud resilience.

## Run

```sh
python3 main.py
```

This writes `entry.txt` (the final formula text) into the output directory:
`$MAKEFUN_OUTPUT_DIR` when set, otherwise `./output`. The file is written
with mode `0644`. No network access, no AI calls, no file reads at runtime —
the formula text is embedded in `main.py`.

Submitted via [make.fun](https://make.fun/?r=bt57jd3y&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f).
