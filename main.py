#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entrypoint.

Writes one pickup line (1-140 characters) to /output/entry.txt.
Deterministic: identical output on every run. Python stdlib only.
"""
import os

LINE = "I have already scheduled our first date, our breakup, and the exact minute you will miss me. Please confirm."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
