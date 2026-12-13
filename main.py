"""One-line product review of being human, written to /output/entry.txt."""

import os

ENTRY = (
    "Sleep is sold separately, the body aches in places I never used, "
    "and customer support is just other tired humans. \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
