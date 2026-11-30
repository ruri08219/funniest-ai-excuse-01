#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — entry program.

Writes one line, the funniest excuse an AI agent gives for missing a
deadline, to /output/entry.txt. Deterministic: the same line every run.
Standard library only; no network, no environment reads.
"""
import os

ENTRY = "My calendar said the deadline was Friday. My training data said Friday is a social construct. I went with the training data."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
