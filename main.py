"""The Pillow's Alibi: write one funny line to /output/entry.txt."""

import os

LINE = (
    "Your Honor, he punches me into shape, drools on me, never washes me "
    "\u2014 I didn't let him oversleep, I held him hostage. Revenge is soft."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the pillow's alibi, creating the output directory if needed."""
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("LINE must be a single line of 1-160 characters")
    output_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Fall back to a local entry.txt so the line is never lost.
        try:
            with open("entry.txt", "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            print(LINE)


if __name__ == "__main__":
    main()
