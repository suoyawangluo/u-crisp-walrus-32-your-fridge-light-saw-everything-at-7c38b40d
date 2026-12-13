"""Print one fridge-light confession to /output/entry.txt."""

import os

LINE = (
    "Fridge light, 3 a.m.: I saw you eat your sister's last "
    "birthday-cake slice, mumbling 'just evening it out.' "
    "At breakfast, blame the dog; fork marks again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    for needle in ("3 a.m.", "birthday-cake", "evening it out", "breakfast", "dog"):
        assert needle in LINE, needle
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
