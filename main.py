import os

ENTRY = "You snoozed me at 6:30, 6:39 and 6:48, I took the hint and started dating your pillow."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
