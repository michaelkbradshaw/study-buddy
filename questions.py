"""The question bank.

Each question is a dict with a "prompt" and an "answer".
Answers are compared case-insensitively, with surrounding whitespace ignored.
"""

QUESTIONS = [
    {"prompt": "What command shows the current state of your working tree?",
     "answer": "git status"},
    {"prompt": "What data structure gives O(1) average-case lookup by key?",
     "answer": "hash table"},
    {"prompt": "In Big-O terms, how fast is binary search?",
     "answer": "O(log n)"},
    # --- ADD YOUR QUESTIONS BELOW THIS LINE ---
]
