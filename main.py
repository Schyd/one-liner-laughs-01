#!/usr/bin/env python3
"""One-Liner Laughs entry: writes the one-liner from entry.txt to the output dir."""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", here)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    entry_path = os.path.join(input_dir, "entry.txt")
    with open(entry_path, "r", encoding="utf-8") as f:
        line = f.read()
    # Only create the output dir; never delete it (the grader mounts it).
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
    raise SystemExit(0)
