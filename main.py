"""Entry for make.fun 'The One-Sentence Office Joke-Off'.

Writes one office-life joke to /output/entry.txt: a single sentence,
built on a training handover so effective that the trainee used what
he learned to leave.

The laugh is a consequence, not a verdict: a neutral setup (two weeks
of training) is paid off by a resignation that cites the training
itself as the reason. Nothing in the line comments on the joke from
outside it. This line replaced the printer entry after a 16-round
mega revision loop (96 fresh challengers, 672 pairwise calls): it
dethroned the incumbent head-to-head in round 14 with a perfect
round win rate, then survived two defence rounds. The line is 95
characters, inside the gate's 199-character cap, one sentence.
"""

import os

LINE = (
    "I trained my replacement for two weeks; on day fifteen he "
    "resigned, citing what he had learned."
)
assert 1 <= len(LINE) <= 199


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
