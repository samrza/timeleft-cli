#!/usr/bin/env python3
"""timeleft: a tiny CLI that shows how far through the current year you are,
with a progress bar, a panic message for days remaining, and a death quote.

Usage:
    Just run `timeleft` (after installing). No arguments.

Behavior:
    - Uses your system local date (no internet).
    - Includes the current day in the progress.
"""
import datetime
import random
import os
import sys

QUOTES = [
    "It is not that we have a short time to live, but that we waste a lot of it. – Seneca",
    "You could leave life right now. Let that determine what you do and say. – Marcus Aurelius",
    "Do not act as if you were going to live ten thousand years. Death hangs over you. – Marcus Aurelius",
    "Every man dies. Not every man really lives. – (Popularly attributed)",
    "The trouble is, you think you have time. – (Often attributed to Buddha)",
    "Memento mori. – Remember you must die.",
]

def progress_bar(percent: float, length: int = 40) -> str:
    """Return a simple text progress bar.
    percent: 0.0..1.0
    length: total cells
    """
    # Clamp to [0, 1]
    p = max(0.0, min(1.0, percent))
    filled = int(round(length * p))
    return "[" + ("█" * filled) + ("-" * (length - filled)) + "]"

def main() -> None:
    today = datetime.date.today()
    year_start = datetime.date(today.year, 1, 1)
    year_end = datetime.date(today.year, 12, 31)

    total_days = (year_end - year_start).days + 1  # include both ends
    passed_days = (today - year_start).days + 1    # include today
    remaining_days = (year_end - today).days       # days after today

    percent = passed_days / total_days
    bar = progress_bar(percent, length=40)

    # Panic flavor based on remaining days
    if remaining_days <= 0:
        panic = "Time's up. Today is the last day of the year!"
    elif remaining_days <= 7:
        panic = f"FINAL WEEK! {remaining_days} day(s) left in {today.year}!"
    elif remaining_days <= 30:
        panic = f"Crunch time. {remaining_days} days left in {today.year}."
    else:
        panic = f"Only {remaining_days} days left in {today.year}."

    quote = random.choice(QUOTES)

    # Optional: allow users to disable emojis if their terminal can't render them
    no_emoji = os.environ.get("TIMELEFT_NO_EMOJI", "").lower() in {"1", "true", "yes"}
    cal_emoji = "" if no_emoji else "📅 "
    panic_emoji = "" if no_emoji else "😱 "
    quote_emoji = "" if no_emoji else "💭 "

    print(f"\n{cal_emoji}Year Progress: {percent*100:.1f}%")
    print(f"{bar} {passed_days} / {total_days} days\n")
    print(f"{panic_emoji}Panic Mode: {panic}\n")
    print(f"{quote_emoji}Death Quote:\n{quote}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
