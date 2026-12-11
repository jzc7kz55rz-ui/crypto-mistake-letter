"""A short letter for the morning after a first crypto mistake, kept warm."""

import os

LETTER = (
    "Hey \u2014 first, breathe. That sick drop in your stomach isn't proof you're bad at this; "
    "it's the tuition everyone pays once, usually for trusting excitement more than a plan. "
    "Keep the lesson, not the shame: next time, decide the amount you can afford to lose and "
    "the reason you'd sell before you buy, then write both down. You didn't lose your future; "
    "you bought information the expensive way. I'm still in your corner, and one bad trade "
    "doesn't get to name you."
)
CAP = 700
FILENAME = "entry.txt"


def checked_letter():
    cleaned = LETTER.strip()
    if not 1 <= len(cleaned) <= CAP:
        raise ValueError("letter longer than the cap allows")
    return cleaned


def destination():
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        return FILENAME
    return os.path.join(folder, FILENAME)


def main():
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(checked_letter())


if __name__ == "__main__":
    main()
