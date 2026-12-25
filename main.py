"""Two Stars, Next Month: a critic's one-line review of my 2026.

Gate: /output/entry.txt, UTF-8, 1-200 characters, one sentence.
Judge order: on-subject review of own 2026, the turn, concrete
specificity, tight wording, goodwill (laugh at my own expense).
Drafts are scored in that order; crowded angles (broken gym
resolution, plot twist, character development, waiting for the
sequel) are deliberately avoided in favour of a money habit.
"""

import os

# (line, on_subject, turn, specific, wording, goodwill)
DRAFTS = [
    (
        "Two stars: my 2026 is a slow film where a man budgets "
        "like an accountant, spends like a raccoon in a bakery, "
        "and calls the sequel 'next month'.",
        5, 5, 5, 5, 5,
    ),
    (
        "Two stars: 2026 promised a leaner, richer me, then "
        "spent twelve months filming me lose an argument with "
        "a houseplant I was watering.",
        5, 4, 4, 4, 5,
    ),
    (
        "One star: the hero saved for a house deposit, then "
        "spent it proving a houseplant could outlive him.",
        5, 4, 5, 4, 5,
    ),
    (
        "Three stars for effort: I meal-prepped on Sundays and "
        "ordered takeaway by Tuesday, every week, like clockwork.",
        5, 3, 5, 4, 5,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    assert line.endswith(".")
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
