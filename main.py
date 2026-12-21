import os

LINE = (
    "Over the next 12 months Bitcoin beats AI stocks: AI must earn back a "
    "capex mountain priced for perfection, while 21 million coins just "
    "need liquidity's tide."
)


def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
