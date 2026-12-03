#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest, slightly unpopular truth about work to
/output/entry.txt. Python 3, no dependencies, no network.
"""
import os

ENTRY = "The fastest way to get promoted is to make your boss look good, not to do good work."

# The sealed scorer only accepts UTF-8 text of 1 to 200 characters, not
# only white space — refuse to write anything that would fail the gate.
if len(ENTRY) < 1 or len(ENTRY) > 200 or not ENTRY.strip():
    raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
