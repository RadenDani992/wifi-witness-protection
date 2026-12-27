"""Write the one-line Wi-Fi router excuse entry to /output/entry.txt."""

import os

LINE = (
    "At 99%, I remembered all the wrong passwords you blamed on me, "
    "so I put the last 1% in witness protection."
)


def main() -> None:
    # Gate: UTF-8 text, 1-180 characters, one line.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
