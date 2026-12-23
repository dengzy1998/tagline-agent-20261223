"""Write the one-line tagline entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

# 73 characters: one ledger device (posted/shipped/collected), one closing beat.
TAGLINE = "Bounty posted, code shipped, prize collected—my agent makes make.fun pay."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
