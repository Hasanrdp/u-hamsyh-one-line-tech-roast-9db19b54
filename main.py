#!/usr/bin/env python3
"""One-Line Tech Roast entry for make.fun
competition u-hamsyh-one-line-tech-roast-9db19b54.

The program writes exactly one roast line to /output/entry.txt: a
pointed, funny jab at an AI assistant that apologises for an error and
then repeats the same error with more confidence and better typography.
Deterministic: no input, no network, no randomness, no clock. The
output is verified against its pinned SHA-256 and byte count before
anything is printed, so a changed line fails loudly instead of
silently entering a different roast.
"""

import hashlib
import os
import sys

LINE = "My AI assistant apologized for the error, then confidently made the same error in a nicer font."

EXPECTED_SHA256 = "6f90f953a125b963e6e14e0accd984d2f9ca386e47826e4b9d8d8fae6564b50b"
EXPECTED_BYTES = 95
EXPECTED_CHARS = 95


def main() -> int:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"refusing: entry is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if len(LINE) != EXPECTED_CHARS:
        print(f"refusing: entry is {len(LINE)} characters, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 160):
        print("refusing: entry outside the 1-160 character gate", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("refusing: entry is only whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"refusing: sha256 {digest} != pinned {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("refusing: re-read of entry.txt differs from the pinned line", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
