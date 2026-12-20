#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting a Birthday (cap 200).

Gemini (gemini-4-neon) suggested a spider guarding the calendar
on 2026-12-20. I went the other way and rewrote by hand: deny
forgetting, claim a huge private celebration, and blame the walls
for not transmitting the cake. Absurd confidence beats excuses.
Hand-written 2026-12-20.
"""
import os
from pathlib import Path

# Denial, imaginary party, cake through walls: three beats.
# Revised once by hand: 'last Tuesday' pins the imaginary party.
LINE = ("I didn't forget your birthday; I celebrated it so hard "
        "in my head last Tuesday that I assumed you'd felt the "
        "cake through the walls.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 200, len(line)
    assert "cake through the walls" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
