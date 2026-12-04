from pathlib import Path

LINE = (
    "Bald sir, $8 pocket comb, lifetime no-tangle guarantee: "
    "carry it visibly and everyone assumes your hair is somewhere "
    "more impressive."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
