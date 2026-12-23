"""The washing machine finally explains the missing blue-striped sock."""
import os

LINE = (
    "I kept the blue-striped sock on purpose: you overload me every Sunday, "
    "then act shocked that I finally charged rent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
