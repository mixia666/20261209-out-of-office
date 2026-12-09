#!/usr/bin/env python3
"""Write one short out-of-office auto-reply line to /output/entry.txt.

The line has to read like something a real person would actually set as
their away message: warm, a little funny, and honest about being gone.
"""

import os

LINE = (
    "Out of office until Monday — your email will be "
    "ignored in the order it was received."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"line is {len(text)} chars, must be 1-120"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
