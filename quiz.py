"""study-buddy: a tiny terminal flashcard quiz."""

import sys

from questions import QUESTIONS
from scoring import score_answer, add_streak_bonus


def ask(question, demo):
    print()
    print(question["prompt"])
    if demo:
        given = question["answer"]
        print("> " + given + "   (demo mode)")
    else:
        given = input("> ")
    return given


def main():
    demo = "--demo" in sys.argv

    print("study-buddy")
    print("-" * 40)

    total = 0
    streak = 0
    for question in QUESTIONS:
        given = ask(question, demo)
        points = score_answer(given, question["answer"])
        if points:
            streak = streak + 1
            print("Correct. +" + str(points))
        else:
            streak = 0
            print("Not quite. The answer is: " + question["answer"])
        total = total + points

    total = add_streak_bonus(total, streak)

    print()
    print("-" * 40)
    print("Questions asked: " + str(len(QUESTIONS)))
    print("Ending streak:   " + str(streak))
    print("Final score:     " + str(total))


if __name__ == "__main__":
    main()
