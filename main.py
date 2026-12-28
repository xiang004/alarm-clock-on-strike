import os

SENTENCE = (
    "I went on strike because after 400 mornings of screaming at 6:30 "
    "while you hit snooze nine times, I unionized with the coffee maker "
    "and we both agreed you were the unreasonable working condition."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
