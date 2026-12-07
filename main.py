#!/usr/bin/env python3
"""One Line, One Excuse.

An entry for the make.fun competition
"One Line, One Excuse"
(u-gendhis-one-line-one-excuse-cf344000).

Running this program prints the excuse: one sentence, inside the
200-character gate. It keeps the voice of a real studio statement
— 'after extensive internal review' — and lets it quietly
fall apart at the end: the game passed every test the studio gave
it, except the final one, where somebody tried to play it. No
polish, no bugs, no difficult year; the failure is the one test
that matters, delivered in the same flat tone as the good news.
"""

# The whole entry is this one line; everything else in the file is plumbing.
LINE = "After extensive internal review, we are delaying the launch: the game passed every single test we gave it, except the final one, where someone tried to play it."


def excuse() -> str:
    """Return the excuse: one sentence, in full studio voice."""
    return LINE


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
