"""What Your Rice Cooker Has Been Waiting to Say.

One line, in the voice of the rice cooker itself: a patient machine with
a long memory, finally saying the thing it has held in for years.
Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR) and prints it.
Standard library only.
"""

import os

LINE = "Every night you lift my lid mid-steam to peek, then blame me for the crunch. Ten years of this. Ten years."
# 106 chars: one breath, machine's voice, the turn lands on the last two words.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
