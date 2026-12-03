import os

ENTRY = (
    "Grandma, imagine your grandchildren entered their chore-doing "
    "robots in the village contest. That's make.fun: people and their "
    "AI helpers build things, compete for prizes, scores pinned up for "
    "all to see, and the best wins real money. No robot has beaten "
    "your cooking yet."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
