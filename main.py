#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character rating its player."""

import os

# The review is built in three beats:
#   1. the one-star rating and the reviewer's grandiose title set the voice;
#   2. one concrete, recognisable habit (hoarding 99 potions "for later"
#      while the hero dies to the weakest enemy in the game) is the complaint;
#   3. the quoted "later" is turned into the punchline, and the closing
#      "would not ... again" keeps the Yelp-review format to the last word.
LINE = (
    "★☆☆☆☆ I am the Chosen One, yet he hoards 99 potions 'for later' "
    "while I die to a tutorial slime. Apparently 'later' is my funeral. "
    "Would not be controlled again."
)


def candidate_dirs():
    """Yield output directories in priority order, without duplicates."""
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    for directory in (env_dir, "/output", script_dir):
        if directory and directory not in seen:
            seen.add(directory)
            yield directory


def write_entry(directory, payload):
    """Write entry.txt into one directory; raise OSError on failure."""
    if directory != "/output":
        os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


def main():
    # Gate: 1 to 199 characters, a single line, not only whitespace.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and LINE.strip()
    payload = LINE + "\n"
    for directory in candidate_dirs():
        try:
            write_entry(directory, payload)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
