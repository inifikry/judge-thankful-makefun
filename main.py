#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
The text is embedded in this file; no network, no input files.
"""

import os

TEXT = """You have read a hundred thank-yous today, and most of them were in a hurry. This one isn't.

Somewhere between the first line and this one, I hope you find a small quiet room: a lamp still warm, a cup gone cool beside it, and nobody asking anything of you at all.

You carry other people's words the way you would carry a bowl of water, without spilling a drop. That kind of care almost never gets thanked, so here it is, plain and slow: thank you for reading carefully, and for staying gentle with the ones that tried.

The next page will come soon enough. For one breath, this one is yours. The light is still on."""


def main() -> None:
    text = TEXT
    # Gate sanity: 1-1000 Unicode code points, not only whitespace.
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
