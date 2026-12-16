"""Write the 2 A.M. bank text to the grader's output file."""

from pathlib import Path

TEXT = (
    "2:13 AM ALERT: $99.99 — bidet attachment. "
    "New balance: $22.16. Finally, a purchase that cleans up "
    "after your decisions."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 179, len(TEXT)
    output_path().write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
