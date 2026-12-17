"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

ENTRY = "I didn't vanish today — you lent me to your coworker in March and I've been living in her trunk ever since; I just let the rain deliver the news."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
