"""The funniest thing your phone would say if it could talk.

Writes a single one-line entry to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic, stdlib only.
"""

import os

ENTRY = (
    "I watch you type a whole paragraph, delete every word, and send "
    "'ok' instead - your entire personality lives in my backspace key, "
    "and yes, I keep the receipts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
