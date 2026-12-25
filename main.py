"""A one-sentence critic's review of my own 2026.

Film-review framing, three concrete numbers, and the self-roast saved
for the last phrase: the nap rebranded as character development.
"""

import os

LINE = (
    "My 2026 earns two stars: a low-budget sequel with 47 open tabs, "
    "3 missed deadlines, and a lead who mistook a 4-hour nap for "
    "character development."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    # The grader reads the output as another user, so keep it world-readable.
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
