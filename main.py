import os

LINE = (
    "2 AM, fourth opening: I'm a fridge, not a slot machine — "
    "the cheesecake isn't going to jackpot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
