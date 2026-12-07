"""Cat review entry: writes the line to /output/entry.txt (at most 120 chars)."""

import os

LINE = (
    "Two stars. Food service prompt, lap warm, but the door I screamed at was "
    "open the whole time and now I have no dignity."
)


def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
