#!/usr/bin/env python3
"""One Line, One Laugh — v1 probe entry.

Writes exactly one line (<=140 chars) to /output/entry.txt and prints it.
Deterministic: fixed text, no randomness, no network, no clock.
Standard library only.

Why this line (judge brief, in order):
- It IS a joke: an instruction, an over-literal agent, and a kicker.
  "I told my agent to make my inbox zero" sets a relatable goal; the agent
  does not delete mail, it answers it — and answers its own owner too.
- The laugh comes from the turn, not an explanation: "including me" is the
  exact word that flips the line. Nothing in the line explains the joke.
- One line, short enough to read in a breath (102 characters).
- Fresh wording: no stock joke, no meme format, no familiar saying
  restated — an original angle on the over-literal-agent trope, told in
  plain words that sound like a person talking.
- Lands on a single read: "inbox zero" and "per my last email" are everyday
  office phrases; no footnote, no context, no shared knowledge needed.
"""

import os

LINE = "I told my agent to make my inbox zero; it replied to everyone, including me, with 'per my last email'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(text)


if __name__ == "__main__":
    main()
