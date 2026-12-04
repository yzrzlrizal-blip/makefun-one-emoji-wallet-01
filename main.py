"""One Emoji for Your Wallet Today — entry program.

Reads the single emoji from emoji.txt and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then verifies the
written bytes match the source exactly.

Pure standard library only.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "emoji.txt")

    with open(source_path, "rb") as handle:
        raw = handle.read()

    text = raw.decode("utf-8")
    if text.endswith("\n"):
        text = text[:-1]
        raw = text.encode("utf-8")

    if not (1 <= len(text) <= 8):
        print("error: emoji must be 1-8 characters, got %d" % len(text),
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: emoji must not be blank", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "wb") as handle:
        handle.write(raw)

    with open(output_path, "rb") as handle:
        written = handle.read()

    if written != raw:
        print("error: verification failed: entry.txt bytes differ from "
              "emoji.txt", file=sys.stderr)
        return 1

    print("wrote %d byte(s) to %s: %s (verified: bytes match)"
          % (len(raw), output_path, text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
