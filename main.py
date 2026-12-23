import os

ENTRY = (
    "Your 6:47 said 'gym' and your 6:52 said 'gym for real,' "
    "so I hit snooze on myself and let the lying start without me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 160
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
