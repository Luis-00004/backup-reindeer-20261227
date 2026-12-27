#!/usr/bin/env python3
"""Santa's backup reindeer, one-line naming (make.fun entry).

Generator Gus is not a spare with a similar glow. He is a pull-start
generator: Santa yanks the cord and Gus coughs to life only when
Rudolph's nose blacks out, so the backup plan is literally a backup
generator for the light that guides the sleigh. The recoil-start
mechanism is the joke and the logic at once: Gus sputters and needs
warming up, so he only makes sense as emergency power cranked in a
blackout, never as the everyday lead.
"""

import os

LINE = (
    "Generator Gus, Santa's backup reindeer: Santa pull-starts him only "
    "when Rudolph's nose blacks out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160  # kit gate: 1-160 characters
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
