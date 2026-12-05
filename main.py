#!/usr/bin/env python3
"""Viral AI One-Line Jokes — acct1 entry.

Writes one original one-line joke about AI to /output/entry.txt.
Standard library only.
"""

import os

JOKE = (
    # The punchline lands on the gap between knowing and doing: the model
    # can describe the action in ten thousand phrasings yet cannot perform
    # the one trivial thing the sentence is about.
    "I trained on the entire internet, so I know ten thousand ways to say "
    "'turn off the lights' — and not a single one that actually turns them off."
)

MAX_CHARS = 280


def main():
    joke = JOKE.strip()
    assert joke, "joke must not be empty"
    assert "\n" not in joke, "joke must be a single line"
    assert len(joke) <= MAX_CHARS, f"joke is {len(joke)} chars, over {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)
    print(f"Wrote {len(joke)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
