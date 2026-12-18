"""Emit the umbrella's one-line excuse for this bounty.

Running the module writes the line, plus a trailing newline, into
entry.txt inside the MAKEFUN_OUTPUT_DIR directory, which defaults
to /output.
"""

import os
from pathlib import Path

ENTRY = "I didn't vanish, I defected: one gust turned my cousin inside out, and the café stand was offering dry asylum and a new identity."


def main() -> None:
    """Write the umbrella's excuse to the output directory."""
    assert 1 <= len(ENTRY) <= 280, "umbrella entry length drifted"
    assert "\n" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
