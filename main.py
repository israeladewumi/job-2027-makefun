"""Your Job in 2027: The Sharpest Line entry program.

Writes one sentence to entry.txt: a prediction about what AI
does to one specific job by 2027. The job is data annotation,
told through one worker, and the twist is pinned to how that
work is really paid: per task, per disagreement, against the
very labels the worker wrote to train the model.
"""

import os
import sys


def build_line():
    opening = "By 2027, the data annotator spends their shifts "
    twist = "grading the model trained on their own labels, "
    sting = "paid per disagreement with themselves."
    return opening + twist + sting


def main():
    line = build_line()
    if len(line) > 140:
        print("line exceeds the 140 character gate", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote " + path + " (" + str(len(line)) + " characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
