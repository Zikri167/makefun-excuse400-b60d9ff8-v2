"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "The other 399 lines are load-bearing comments "
    "explaining why we don't touch the first line."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
