"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the houseplant's one-line text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = "You watered the succulent twice and left me to audition for kindling. Rude."

# The gate allows 1-140 characters and at most 20 words;
# fail loudly instead of shipping an invalid entry.
MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1-{MAX_CHARS}")
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(ENTRY.split())} words, limit is {MAX_WORDS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
