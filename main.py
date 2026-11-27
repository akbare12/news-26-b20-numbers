#!/usr/bin/env python3
"""news-26-b20-numbers — layout V18 entry point.

Copies the pre-rendered entry.png (built by gen.py from the verified
26 Nov 2026 canon) to the grader's output directory. Standard library
only: no PIL, no numpy, no network. The grader runs this program in a
read-only copy of the repo, so the image must travel with the code.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return dst


if __name__ == "__main__":
    # Prints the destination path; exit code 0 means the copy succeeded.
    print(main())
