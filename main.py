import os

LINE = (
    "He works 60 hours a week to pay rent on a flat I own, serves my "
    "breakfast at 5 a.m., and calls three years of failed dates 'keeping "
    "his options open.' I sleep 16 hours a day and run this house."
)


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
