#!/usr/bin/env python3
"""Deterministic hook first-line scorer (rough signal, NOT a predictor).

Scores a candidate opening line for a Short on five simple, measurable
properties and prints a reproducible 0-10 score with a per-factor breakdown.
Same input always gives the same output — that is the whole point: it sits
beside LLM judgment as a stable reference signal, never replaces it.

Usage:
    python3 hook_score.py "오늘 토끼띠인 분들, 이거 하나만 보세요"
    python3 hook_score.py line1 line2 line3
    printf 'line one\nline two\n' | python3 hook_score.py -

Zero dependencies. Python 3.8+.
"""

import re
import sys

# --- factor vocabularies (deliberately small and visible) -------------------

NUMBER_WORDS_KO = ["한", "두", "세", "네", "다섯", "여섯", "일곱", "여덟", "아홉", "열"]
QUESTION_ENDINGS_KO = ["까요", "나요", "인가요", "을까요", "을까", "인가", "죠?"]
QUESTION_STARTERS_EN = ("why", "how", "what", "when", "which", "do you", "did you", "is your")
SECOND_PERSON = ["당신", "여러분", "분들", "님", "you", "your"]
CURIOSITY_MARKERS = [
    "이유", "비밀", "사실은", "사실", "마지막", "아무도", "놓치", "달라",
    "반대", "주목", "why", "secret", "nobody", "last", "never", "actually",
    "reason", "changes", "wrong",
]


def score_length(text):
    """Shorts first lines land best short. Ideal band 12-40 chars -> 2.5."""
    n = len(text)
    if 12 <= n <= 40:
        return 2.5
    if 8 <= n <= 11 or 41 <= n <= 55:
        return 1.5
    if 5 <= n <= 7 or 56 <= n <= 70:
        return 0.75
    return 0.25


def score_number(text):
    if re.search(r"\d", text):
        return 1.5
    low = text.lower()
    if any(w in text for w in NUMBER_WORDS_KO) or re.search(
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\b", low
    ):
        return 1.0
    return 0.0


def score_question(text):
    if "?" in text or "？" in text:
        return 1.5
    if any(text.rstrip().endswith(e) or e in text for e in QUESTION_ENDINGS_KO):
        return 1.0
    if text.lower().startswith(QUESTION_STARTERS_EN):
        return 1.0
    return 0.0


def score_second_person(text):
    low = text.lower()
    if any(w in text for w in SECOND_PERSON[:4]) or re.search(r"\byou(r)?\b", low):
        return 1.5
    return 0.0


def score_curiosity(text):
    low = text.lower()
    hits = [m for m in CURIOSITY_MARKERS if m in text or m in low]
    return min(len(hits), 3) * 1.0, hits


def score_line(text):
    curiosity, hits = score_curiosity(text)
    parts = {
        "length_fit (0-2.5)": score_length(text),
        "number (0-1.5)": score_number(text),
        "question_form (0-1.5)": score_question(text),
        "second_person (0-1.5)": score_second_person(text),
        "curiosity_markers (0-3)": curiosity,
    }
    total = round(sum(parts.values()), 2)
    return total, parts, hits


def main(argv):
    args = [a for a in argv[1:] if a != "--"]
    if not args:
        print(__doc__)
        return 2
    if args == ["-"]:
        lines = [ln.strip() for ln in sys.stdin if ln.strip()]
    else:
        lines = args
    for line in lines:
        total, parts, hits = score_line(line)
        print(f"LINE: {line}")
        for name, val in parts.items():
            print(f"  {name}: {val}")
        if hits:
            print(f"  markers found: {', '.join(hits)}")
        print(f"  TOTAL: {total}/10  (rough signal only — not a view predictor)")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
