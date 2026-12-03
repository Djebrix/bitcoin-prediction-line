"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast to /output/entry.txt.

The forecast is a fixed, reasoned call written at build time from the
market data available on 2026-12-04 (BTC crashed ~10-12% on 3 Dec 2026,
from ~$59,500 to ~$53,000, on the NSA/Cloudflare cryptography warnings
and ETF outflows; intraday low ~$50,900 held on ~$82B volume). The
program itself takes no input and makes no network call: it emits the
same deterministic text on every run.
"""

import os

TEXT = (
    "Bitcoin closes 6 Dec at $55,000. The 3 Dec crash from ~$59,500 to "
    "~$53,000 on the NSA/Cloudflare scare and ETF outflows was "
    "capitulation: $50,900 held on $82B volume. Buyers defend $50k–$55k, "
    "so relief retakes $55,000. Wrong if the close breaks $50,900; "
    "that opens $48,000."
)


def main() -> None:
    # Gate: entry must be 1-280 chars; fail loudly instead of writing bad output.
    text = TEXT.strip()
    if not text or len(text) > 280:
        raise ValueError(f"entry text must be 1-280 chars, got {len(text)}")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
