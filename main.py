#!/usr/bin/env python3
"""Rapid BTC Call Sprint — print the one-line BTC call in call.txt.

Reads call.txt from the repository root, prints it exactly to stdout,
and mirrors it to $MAKEFUN_OUTPUT_DIR/call.txt (mode 0644) when that
directory is set. Python 3 stdlib only, no network.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    call_path = os.path.join(here, "call.txt")
    with open(call_path, "r", encoding="utf-8") as f:
        call = f.read()
    # The call is exactly one line, short and punchy by design.
    call = call.strip("\n")
    if not call or "\n" in call:
        sys.stderr.write("error: call.txt must hold exactly one non-empty line\n")
        return 1
    if len(call) > 200:
        sys.stderr.write("error: call is longer than 200 characters\n")
        return 1
    sys.stdout.write(call + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "call.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(call + "\n")
        os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
