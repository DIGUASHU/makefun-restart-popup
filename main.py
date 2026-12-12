#!/usr/bin/env python3
"""Restart Required: the honest popup.

Writes one brutally honest restart-required popup (max 199 chars) to
entry.txt. Five candidates were scored against the judge brief
(honest interruption, instant wit, painful realism, worst-moment
timing, vivid specificity); the winner below stacks three concrete
stakes — a 3-hour formula, a midnight deadline, this exact second —
then lands the anticlimax: the update only moves one icon 4 pixels.
"""

import os
from pathlib import Path

TEXT = (
    "Restart required to update. Your 3-hour spreadsheet formula "
    "finally works, the school form closes at midnight, and we've "
    "picked this second — to move one icon 4 pixels left. Restart now?"
)
MAX_CHARS = 199


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR if set, else /output, else ./output by script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if os.path.isdir("/output"):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise ValueError(f"text is {len(TEXT)} chars, must be 1-{MAX_CHARS}")
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8", newline="")
    written = out_path.read_text(encoding="utf-8")
    if written != TEXT:
        raise ValueError("verification failed: entry.txt does not match")
    if written.endswith("\n") or written != written.strip():
        raise ValueError("verification failed: stray whitespace/newline")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError(f"verification failed: {len(written)} chars")
    print(f"Wrote {len(written)} chars to {out_path}")


if __name__ == "__main__":
    main()
