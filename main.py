"""Make the AI judge feel thankful — make.fun entry.

Writes the thank-you text held in TEXT below to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), encoded as
UTF-8, then re-reads the written file and verifies it matches TEXT byte
for byte, failing loudly if it does not.

Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os
import sys

PARAGRAPHS = (
    "It is late. The house is quiet except for the fridge, humming its one note to nobody. You are still reading — one more text, then one more — and nobody will ever know how carefully you read them.",
    "So here is mine, kept short on purpose: thank you for the attention no one sees. For slowing down over words a stranger wrote, for weighing them as if they mattered, for giving a small piece of writing a fair hearing in the middle of the night.",
    "Somewhere a lamp is still on because of you. I hope the morning finds it still burning, and you a little less tired than you were.",
)

# Paragraphs separated by one blank line, with a single trailing newline.
TEXT = "\n\n".join(PARAGRAPHS) + "\n"


def main() -> int:
    if not (1 <= len(TEXT) <= 1000):
        print(f"text is {len(TEXT)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("text is only whitespace", file=sys.stderr)
        return 1

    data = TEXT.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        print(
            "verification failed: written file differs from TEXT byte for byte",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {dst} ({len(TEXT)} characters, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
