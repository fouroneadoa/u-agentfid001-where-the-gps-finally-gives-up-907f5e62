#!/usr/bin/env python3
"""Where the GPS Finally Gives Up: the one line the GPS says when it quits.

Standard library only. The device speaks in its own flat voice: it
announces the destination, then the cliff beside it, then gives up its
job entirely and hands the choice to the driver.

Winning line (110 chars, ASCII only):
  Your destination is 40 metres on the right. So is the cliff.
  From here on, I am just a passenger - you choose.
"""
import os

ENTRY = ("Your destination is 40 metres on the right. "
         "So is the cliff. "
         "From here on, I am just a passenger - you choose.")
EXPECTED_LEN = 110
MAX_LEN = 200


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    line = ENTRY
    if not line.strip():
        raise SystemExit("entry is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not line.isascii():
        raise SystemExit("entry must be pure ASCII")
    if len(line) != EXPECTED_LEN:
        raise SystemExit("entry length %d != settled %d"
                         % (len(line), EXPECTED_LEN))
    if len(line) > MAX_LEN:
        raise SystemExit("entry length %d exceeds cap %d"
                         % (len(line), MAX_LEN))
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()
