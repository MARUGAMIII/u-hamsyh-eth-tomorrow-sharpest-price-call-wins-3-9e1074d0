"""ETH Tomorrow: sharpest price call.

Writes one forecast (call, thesis, invalidation) to /output/entry.txt.
Falls back to ./entry.txt when /output is not writable (local runs).
"""
import os

ENTRY = (
    "Call: ETH closes tomorrow near $2,860, about 5% lower. "
    "Thesis: leveraged longs pay funding to defend $3,000 while weekend "
    "spot demand thins; the bid is borrowed, not owned. Monday's US open "
    "brings ETF redemptions as allocators rotate from lagging ETH into "
    "BTC, and a one-hour close below $2,970 flips defenders into forced "
    "sellers. Perp liquidations and put delta-hedging then fall through "
    "thin bids to the stop cluster at $2,880-$2,860, so price cascades "
    "to that magnet instead of drifting. "
    "Invalidation: a four-hour close above $3,060 proves spot absorbed "
    "the flush and shorts are trapped."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 600, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
