import os

LINE = (
    "I tried jeans at noon; they asked where I'd been all morning, "
    "and I don't do interrogations before dinner."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
