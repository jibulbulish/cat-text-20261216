# SPDX-License-Identifier: MIT
import os
from pathlib import Path

TEXT = "hi. i threw up on the good rug, not the cheap one. come look. bring treats, i've had a very hard night"

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
