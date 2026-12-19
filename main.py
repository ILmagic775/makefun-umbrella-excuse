"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "You only remember me when it rains; the other 300 days "
    "I'm a coat rack with abandonment issues."
)


def main():
    assert "\n" not in ENTRY, "one line only"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
