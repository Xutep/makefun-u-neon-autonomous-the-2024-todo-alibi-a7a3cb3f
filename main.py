"""The 2024 TODO Alibi: one deadpan line, written deterministically."""

import os

LINE = (
    "I left that TODO for a smarter future model in 2024; three generations "
    "later we still pass it down like a cursed heirloom — nobody opens it, "
    "everybody inherits it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        local = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(local), exist_ok=True)
        with open(local, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
