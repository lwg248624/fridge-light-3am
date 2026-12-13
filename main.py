import os

LINE = (
    "3 a.m.: that's your sister's tiramisu, 'just checking it's still good' won't save you, "
    "and at breakfast you'll blame the cat — who was asleep on your pillow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
