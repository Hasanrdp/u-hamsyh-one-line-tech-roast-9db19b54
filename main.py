#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes one line to /output/entry.txt: the funniest excuse-style tech roast
an AI assistant gives — it apologises for an error, then confidently makes
the very same error again, only in a nicer font.

The line:
    My AI assistant apologized for the error, then confidently made the
    same error in a nicer font.

Why it lands: the apology sounds responsible, the second half quietly
admits nothing was actually fixed — the only improvement is typography.
One line, one joke, no setup beyond the premise itself.

Deterministic: the output is a fixed string, verified here against its
pinned SHA-256 and byte count before anything is printed.
"""

import hashlib
import os
import sys

ENTRY = "My AI assistant apologized for the error, then confidently made the same error in a nicer font."

# Pinned expected output: 95 characters, 95 bytes (plain ASCII, no multibyte,
# no trailing newline — the file holds exactly the line itself).
EXPECTED_SHA256 = "6f90f953a125b963e6e14e0accd984d2f9ca386e47826e4b9d8d8fae6564b50b"
EXPECTED_BYTES = 95
EXPECTED_CHARS = 95


def main() -> int:
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"expected {EXPECTED_BYTES} bytes, got {len(data)}", file=sys.stderr)
        return 1
    if len(ENTRY) != EXPECTED_CHARS:
        print(f"expected {EXPECTED_CHARS} chars, got {len(ENTRY)}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"expected sha256 {EXPECTED_SHA256}, got {digest}", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY.strip()) <= 180):
        print("entry fails the 1-180 character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Read the file back and confirm what landed on disk is exactly the
    # pinned output, not just what we meant to write.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch on entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
