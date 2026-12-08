#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt and prints it.
"""

import os

SENTENCE = (
    "Before calling a function you did not write, grep the installed "
    "library's source and quote its exact signature and file path."
)

os.makedirs("/output", exist_ok=True)

# The bounty gate: 1 to 200 characters, not only white space.
assert 1 <= len(SENTENCE) <= 200 and SENTENCE.strip(), "entry fails the gate"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)

print(SENTENCE)
