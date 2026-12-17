"""Cron Job Confessions entry.

Writes exactly one excuse, capped at 140 characters, to the
output file the grader reads.
"""

import os


def excuse():
    # The joke is built from the schedule itself: five stars in
    # cron mean every minute, however premium they may look.
    opening = "I read * * * * * as a five-star monthly plan;"
    middle = " cron read it as every minute, so enjoy your"
    ending = " 43,200 premium reminders."
    line = opening + middle + ending
    return line


def main():
    line = excuse()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
