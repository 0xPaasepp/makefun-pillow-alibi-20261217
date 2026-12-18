import os

LINE = (
    "Your honor, I didn't make him late: after six years of drool, "
    "I held his head hostage and he negotiated with the snooze button."
)

assert 1 <= len(LINE) <= 160 and "\n" not in LINE
assert LINE.strip() == LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
