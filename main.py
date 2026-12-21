"""One committed market call for the next twelve months."""

from pathlib import Path

CALL = (
    "Over the next 12 months Bitcoin beats AI stocks: AI must earn back a "
    "capex mountain priced for perfection, while 21 million coins just "
    "need liquidity's tide."
)


def deliver() -> None:
    if not 1 <= len(CALL) <= 180 or "\n" in CALL:
        raise ValueError("call must be one line of 1-180 characters")
    sink = Path("/output/entry.txt")
    sink.parent.mkdir(parents=True, exist_ok=True)
    sink.write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
