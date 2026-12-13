import os

LINE = (
    "I watched him eat Maya's last cold lasagna corner at 3:07, mumbling "
    "'checking it hasn't spoiled' — breakfast will blame Biscuit, "
    "asleep upstairs, sauce-free."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
