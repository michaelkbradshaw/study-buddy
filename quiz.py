"""study-buddy: a tiny terminal flashcard quiz."""

from questions import QUESTIONS


def main():
    print("study-buddy")
    print("-" * 40)
    for q in QUESTIONS:
        input(q["prompt"] + " ")
        print("  answer:", q["answer"])


if __name__ == "__main__":
    main()
