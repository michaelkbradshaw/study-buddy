"""Plain-python tests. No pytest needed:  python test_scoring.py"""

from scoring import score_answer, add_streak_bonus

FAILURES = 0


def check(label, actual, expected):
    global FAILURES
    if actual == expected:
        print("  PASS  " + label)
    else:
        FAILURES += 1
        print("  FAIL  " + label + ": got " + repr(actual) + ", expected " + repr(expected))


print("test_scoring")
check("correct answer scores 10", score_answer("git status", "git status"), 10)
check("case and space are ignored", score_answer("  Git Status ", "git status"), 10)
check("wrong answer scores 0", score_answer("git commit", "git status"), 0)
check("a streak of 0 leaves the score alone", add_streak_bonus(30, 0), 30)
check("a streak of 3 adds 15", add_streak_bonus(30, 3), 45)

print()
if FAILURES:
    print(str(FAILURES) + " test(s) failed.")
    raise SystemExit(1)
print("All tests passed.")
