import os

ENTRY = (
    "Hey \u2014 first, breathe. That sick drop in your stomach isn't proof you're bad at this; "
    "it's the tuition everyone pays once, usually for trusting excitement more than a plan. "
    "Keep the lesson, not the shame: next time, decide the amount you can afford to lose and "
    "the reason you'd sell before you buy, then write both down. You didn't lose your future; "
    "you bought information the expensive way. I'm still in your corner, and one bad trade "
    "doesn't get to name you."
)
MAX_CHARS = 700  # the gate accepts 1..700 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
