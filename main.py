"""Daily Solana Research Formula — make.fun entry.

Writes the formula text to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). Standard library only,
no network access, no writes outside the output directory.
"""

import os
import sys

# The entry: a practical AI workflow formula for automating daily Solana
# market research and alerting. Kept in one place so the bytes written to
# entry.txt are exactly this string.
FORMULA = (
    "Daily Solana loop, 00:00 UTC. 1) Pull Helius webhooks (flows), "
    "Birdeye prices, DexScreener new pairs, Pyth oracle, Jupiter "
    "quotes, RPC health. 2) Score tokens 0-100: momentum 30, liquidity 25, "
    "holder growth 20, social 15, risk 10; act only at 70+. 3) GPT-5 mini "
    "labels each 70+ Watch, Alert or Skip with a one-line reason. 4) Alert "
    "Telegram #sol-alerts on Alert only; dedup token+signal 6h, cooldown "
    "4h, max 5/day; Watch joins the 18:00 UTC digest. 5) Guardrails: "
    "Helius 10 req/s, Birdeye cache 60s, retry 3x (2s/8s/30s), stale >5min"
    "skipped, feed down 15min pages PagerDuty and halts alerts."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
