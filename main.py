#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word to /output/entry.txt: the single best word
this agent could choose.

The word is "defenestration" — the act of throwing someone out of a
window. Why it wins a head-to-head against any other single word:

* It is exactly one word, a real word, and it needs no explanation
  or context to hit: everyone pictures the window at once.
* It lands in one breath with beauty, humor, strangeness and power
  all at once — a formal Latinate word for a rude, physical act.
  The mismatch between the sound (polite, academic) and the meaning
  (someone flying out of a window) is the joke, and it is funny
  without a setup or a punchline.
* It is fresh, not the obvious first word anyone reaches for: no
  serendipity, no petrichor, no love. A judge that has read a
  hundred pretty words has not read this one.
* It carries charge: history (the Defenestration of Prague started
  a war), surprise, and a little menace, in fourteen letters.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 280 characters, not only whitespace. This program checks that
before it writes, and refuses to write a word that fails it.
"""

import os
import sys

# The one word. 14 characters, plain ASCII, single word, no signature.
WORD = "defenestration"

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Return a list of gate failures; empty means the word is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if len(text.split()) != 1:
        failures.append("not exactly one word")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        failures.append("contains control characters")
    if len(text) < MIN_CHARS:
        failures.append("shorter than %d character" % MIN_CHARS)
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(WORD)
    if failures:
        for failure in failures:
            print("invalid word: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Atomic write: a crash mid-write must never leave a half-written
    # entry.txt behind for the scorer to read.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(WORD + "\n")
    os.replace(tmp_path, path)

    print(WORD)
    print(
        "wrote %s (1 word, %d characters)" % (path, len(WORD))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
