"""One-line product review of being human, written to /output/entry.txt."""

import os

ENTRY = (
    "The brain named itself, the skeleton stays wet, and back pain "
    "arrives for the crime of sleeping at a slightly wrong angle. "
    "\u2605\u2605\u2606\u2606\u2606"
)

# Gate checks from the brief: 1-180 characters, at most 25 words,
# one sentence closing with a five-star rating.
assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words"
assert "\n" not in ENTRY
assert ENTRY.endswith("\u2605\u2605\u2606\u2606\u2606")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
