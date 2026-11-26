#!/usr/bin/env python3
"""One-Liner Laughs entry (v2).

Writes a single funny line to /output/entry.txt.

Revision note: v1 had the phone's screen time report shaming its owner
("Brave of you to even look."). v2 keeps the same device-judges-you angle
but lands a sharper, more visual payoff: the smart fridge staging a
serious relationship talk about a 2 a.m. snack. The setup (a notification
from an appliance) is mundane, the turn (a fridge that wants to "talk"
about cheese) is unexpected, and the specific detail — "2 a.m. cheese" —
does the comic work in three words, so the line stays tight.
"""
import os

ENTRY = "My smart fridge just sent me a notification: 'We need to talk about the 2 a.m. cheese.'"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
