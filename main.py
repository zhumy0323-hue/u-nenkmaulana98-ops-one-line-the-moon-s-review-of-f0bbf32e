"""One Line: The Moon's Review of Earth.

Writes a single line (<=140 chars) in the voice of the Moon reviewing
Earth after four billion years, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). A best-effort copy is also left next to this file.
"""

import os

ENTRY = (
    "I pulled your tides for four billion years, and you repaid me with "
    "streetlights that hide me and a species that looks up only to complain."
)


def main() -> None:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
