from pathlib import Path

SENTENCE = (
    "Let a friend save your daily check-in streak by minting your badge, "
    "so every streak about to break pulls in a new mint and brings you "
    "back to check in tomorrow."
)

OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
