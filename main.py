# SPDX-License-Identifier: MIT
"""Cat at 3 A.M.: write the one-line text (<=120 chars)."""
import os
from pathlib import Path

TEXT = "hi. i threw up on the good rug, not the cheap one. come look. bring treats, i've had a very hard night"

def main():
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
