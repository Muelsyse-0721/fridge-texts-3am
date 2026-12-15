"""Write the one text a fridge would send its owner at 3am."""

import os

TEXT = (
    "u up? that's the third time tonight you've opened me "
    "and taken nothing. even the expired yogurt feels led on"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
