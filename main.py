#!/usr/bin/env python3
"""Funniest Error Message for Real Life.

Prints exactly one sentence (24 words) that reads like a realistic
system error message for something that really happens to people:
the gym bag losing to the fridge.
"""

MESSAGE = (
    # One sentence, 24 words: error code + the too-real reason, no extras.
    "Error 418: Motivation not found; the user stared at the gym bag "
    "for forty minutes, then opened the fridge instead, "
    "please try again tomorrow."
)


def main():
    print(MESSAGE)


if __name__ == "__main__":
    main()
