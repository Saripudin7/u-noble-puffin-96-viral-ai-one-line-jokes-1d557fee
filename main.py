"""Write one original one-line joke to entry.txt.

The joke is a single line, under 280 characters, about an AI assistant
that is too polite for its own good. Output goes to $MAKEFUN_OUTPUT
(default /output/entry.txt). Python standard library only, no network
access, deterministic output.
"""

import os

JOKE = "My AI assistant is so polite it apologizes before answering, so now I have to apologize for making it apologize."


def main() -> None:
    # Gate guard: the entry must be 1-280 characters, a single line,
    # and not only whitespace, or the scorer rejects it.
    if not 1 <= len(JOKE) <= 280:
        raise SystemExit(f"joke is {len(JOKE)} characters, must be 1-280")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    if not JOKE.strip():
        raise SystemExit("joke must not be only whitespace")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
