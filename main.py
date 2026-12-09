#!/usr/bin/env python3
"""Write the Wi-Fi Password Punchline Sprint entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Writes the entry text directly; creates no temp, staging, or
dot files in the output directory and never deletes the output directory.
The entry is one line, 130 characters, inside the gate's 1-140 range.
"""

import os
from pathlib import Path

ENTRY = "My Wi-Fi password is so secure even I don't know it — it's on a sticky note under the router, written in handwriting I can't read."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
