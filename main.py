"""Entry for Last Words at 1 Percent.

One line of last words from a phone at 1% battery: the cat
photos, the scrolling, and the charger behind you all along.
"""

import os

ENTRY_TEXT = "Last words at 1%: I carried 214 photos of your cat, 9 hours of scrolling, and one flashlight search for the charger that was plugged in behind you the whole time."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
