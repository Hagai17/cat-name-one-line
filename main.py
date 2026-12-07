import os

LINE = (
    "His name is Doorbell because he announces every visitor, "
    "package, and suspicious leaf, then vanishes before anyone answers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
