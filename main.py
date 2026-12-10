import os

SENTENCE = (
    "Let a friend save your daily check-in streak by minting your badge, "
    "so every streak about to break pulls in a new mint and brings its owner "
    "back to check in."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
