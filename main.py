"""The Dinner Table Argument Line — make.fun entry.

The angle: the clean-plate rule. Every dinner table on earth enforces it —
finish everything on your plate, or you are rude, wasteful, ungrateful.
It is the one food rule nobody questions, drilled into every child, and it
is also the rule that taught a whole generation to eat past fullness and
feel proud of it. The line attacks that sacred rule with a sharp turn:
the pain was not an accident of the rule, it was the lesson, and we
dressed it up as manners. The revision tightened the line itself: "taught us
all to eat until it hurt, then called it good manners" gives the rule the
agency — it did the teaching, and it did the rebranding. It reads like
something a guest blurts out mid-meal while staring at an empty plate and
a full stomach.
"""

ENTRY = "The clean-plate rule taught us all to eat until it hurt, then called it good manners."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    # Single sentence, single line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
