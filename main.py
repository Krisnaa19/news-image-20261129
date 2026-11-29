"""Place the finished news graphic where the grader looks for it.

The picture summarising Sunday 29 November 2026 already exists in
this repository as entry.png. This program moves those exact bytes
to /output/entry.png, the location the competition reads.

Nothing is generated while the program runs: no network calls, no
random numbers, no clock reads. Repeating the run writes the same
bytes again, so the result is identical every time.
"""

from pathlib import Path

IMAGE_FILE = "entry.png"
TARGET_DIR = Path("/output")
TARGET_FILE = TARGET_DIR / IMAGE_FILE


def deliver() -> None:
    """Write the stored graphic to the output path, byte for byte.

    Reads the bundled image once, writes it out, then confirms the
    destination holds exactly as many bytes as the source, so a
    truncated or failed write is caught instead of passing silently.
    """
    origin = Path(__file__).resolve().parent / IMAGE_FILE
    payload = origin.read_bytes()
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_bytes(payload)
    if TARGET_FILE.stat().st_size != len(payload):
        raise IOError("incomplete write: output size does not match source")


deliver()
