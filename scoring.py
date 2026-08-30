"""Scoring rules for study-buddy."""

POINTS_PER_CORRECT = 10
BONUS_PER_STREAK = 5


def score_answer(given, expected):
    """Return points earned for a single answer."""
    if given.strip().lower() == expected.strip().lower():
        return POINTS_PER_CORRECT
    return 0


def add_streak_bonus(score, streak):
    """Reward consecutive correct answers on top of the base score."""
    return score + (streak * BONUS_PER_STREAK)
