import os

LINE = (
    "I joined at 8:59, the link opened last March's Q4 planning doc, "
    "and I presented to myself for 22 minutes."
)


def main():
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
