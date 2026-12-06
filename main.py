"""Hot Take — make.fun entry.

Writes one hot take sentence about AI coding agents to entry.txt.
The sentence is a single controversial-but-true claim: an AI coding
agent can read a whole codebase and still hallucinate an import.
"""

import os

LINE = "An AI coding agent reads your entire codebase, then imports a function that was never written."


def main():
    # Gate self-check: the entry must be exactly one sentence of 1-199 chars.
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if text.count(".") != 1 or "\n" in text:
        raise ValueError("entry must be exactly one sentence on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
