#!/usr/bin/env python3
"""Write the entry for the "One Line: The Funniest Excuse" bounty.

The entry is a compact App Store description for ExcuseMe, a fictional
mobile app that helps a late worker produce a funny, believable excuse
for their boss in seconds.  It opens with the core benefit, explains
concretely what the user can do inside the app (choose a scenario, set
the tone, copy a ready-to-send message), lists scannable features,
embeds one memorable sample excuse, and closes by inviting a download.

The text is deliberately kept under the 500-character gate.  Running
this module writes it, byte for byte, to ``entry.txt`` inside the
directory named by the ``OUTPUT_DIR`` environment variable, falling
back to ``/output`` when the variable is not set.  The output
directory is created if it does not already exist.  Only the Python
standard library is used.
"""

import os
from pathlib import Path

ENTRY = """Late for work? ExcuseMe writes a funny, believable excuse for your boss in 3 seconds.
Pick traffic, train delays, a dead alarm, or toddler chaos, set the tone from professional to absurd, and copy a polished, ready-to-send message.
• 500+ excuses, never repeats twice
• Tone slider and one-tap copy
• Saved favourites for repeat offenders
Try: “Sorry I'm late — my cat sat on my car keys, then demanded a performance review.”
Download ExcuseMe today: arrive late, but legendary."""


def main() -> None:
    """Write ENTRY to ``$OUTPUT_DIR/entry.txt`` as UTF-8 text."""
    if not 1 <= len(ENTRY) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
