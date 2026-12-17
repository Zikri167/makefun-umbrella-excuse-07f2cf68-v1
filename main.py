#!/usr/bin/env python3
"""One-line excuse, told by the umbrella itself."""

import os

LINE = (
    "Please stop looking for me: bent ferrule, canopy reeking of bus seats, "
    "I took the storm's witness protection — you left me in taxis, "
    "it offered me a dry new life."
)


def main() -> None:
    text = LINE.strip() + "\n"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        target = os.path.join(here, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(LINE)


if __name__ == "__main__":
    main()
