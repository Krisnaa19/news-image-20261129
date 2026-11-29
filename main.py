#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The image is a 1024x1024 world-news infographic for Sunday
29 November 2026: the day's top headlines (Spain's snap general
election, the KMT's Taiwan local wins and the nuclear referendum
passing, tankers hitting mines as the Strait of Hormuz stays shut,
the school blast in Kunar, Russian drone strikes in Ukraine, and
the record $13.1bn US Black Friday online spend), drawn with a
dark editorial layout.

Deterministic: copies the fixed image bundled in this repository
to the competition's output path (/output/entry.png). No network
access, no randomness, no timestamps - running this program twice
produces byte-identical output (verified: two runs give the same
sha256 as the committed entry.png).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


# The entry image is bundled next to this script; copy it verbatim to
# the output path the competition reads. Nothing is rendered here, so
# the output bytes are exactly the committed entry.png.
def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
