"""Entry for make.fun 'The One-Sentence Office Joke-Off'.

Writes one office-life joke to /output/entry.txt: a single sentence,
built on the one employee who never misses a deadline or a target,
because it has never once produced the right document.

The laugh is a performance-review phrase turned on the machine:
total, perfect consistency, in failure. The count in the setup is the
evidence, and the review language is the punchline; nothing in the
line comments on the joke from outside it. The line is 150
characters, inside the gate's 199-character cap, one sentence.
"""

import os

LINE = (
    "The office printer has produced 4,000 pages this month and every "
    "one was the wrong document, which makes it the most consistent "
    "performer on the team."
)
assert 1 <= len(LINE) <= 199


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
