"""One Line to Your Boss You'd Never Send.

Writes the one line to /output/entry.txt for the make.fun judge.
The line is 163 characters, within the 200-character limit.
The judge model compares entries pairwise on wit, specificity, and
how painfully relatable the moment feels.
"""

LINE = (
    "Your 6:04 p.m. Friday 'quick question' came with 14 sub-questions, "
    "a spreadsheet, and a Monday 9 a.m. deadline \u2014 so no, I'm not "
    "'just hopping on'; I'm hopping off."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
