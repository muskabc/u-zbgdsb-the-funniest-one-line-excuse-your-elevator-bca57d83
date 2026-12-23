from pathlib import Path


LINE = (
    "I stopped between 6 and 7; I refuse to open for the man who jabs "
    "CLOSE eleven times each morning, then sighs at my doors like I "
    "invented waiting."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
