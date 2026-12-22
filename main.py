"""Write the two-hundred-seventieth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My cabin host read your text at check-in, told 6 cabins, "
    "and now I'm snowed in seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
