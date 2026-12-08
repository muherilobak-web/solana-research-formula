#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the final formula text to entry.txt inside the output directory.
No network, no AI calls, no file reads at runtime: the formula is embedded
below as a plain text constant.
"""

import os

FORMULA = (
    "1. Full run 06:00 & 18:00 WIB; hourly check 08:00-22:00 WIB. "
    "2. CoinGecko: SOL price+24h volume; Helius: txs, fees, whales; "
    "LunarCrush: sentiment. "
    "3. GPT-4o-mini scores momentum, volume, whales 0-100. "
    "4. Alert if >=2 agree: vol +50% vs 7d avg, whale inflow >$1M/24h, "
    "sentiment +20% vs 7d avg. "
    "5. Urgent: Telegram+PagerDuty; low: Slack 19:00 digest; dedup SOL+signal "
    "4h; escalate if score +30 points. "
    "6. Volatile (move >8%/24h): 30min checks, thresholds +25%; quiet: "
    "daily only. "
    "7. Cap $2/day; retry 3x backoff 30s; missing data logged, skipped; "
    "honor rate limits; total failure = emergency alert."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
