#!/usr/bin/env python3
"""Pets Complain — one line, written to /output/entry.txt.

The dog has filed a formal complaint: the cat gets nine lives of
credit while he gets one walk and a performance review.
"""

import os

LINE = "The dog has filed a formal complaint: the cat gets nine lives of credit while he gets one walk and a performance review."


def write_entry(line: str) -> str:
    """Write the line to entry.txt in the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
