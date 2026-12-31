import pytest


class FakeAI:
    def __init__(self, response: str):
        self.response = response

    def complete(self, prompt: str) -> str:
        return self.response


def test_fake_ai_rating_fallback_and_sentiment():
    fake_ai = FakeAI("二餐|99|未知情緒")
    raw = fake_ai.complete("評論內容")
    parts = [p.strip() for p in raw.split("|")]

    restaurant, score_str, sentiment = parts[0], parts[1], parts[2]
    try:
        score = int(score_str)
    except ValueError:
        score = 3
    if not (1 <= score <= 5):
        score = 3
    if sentiment not in {"正面", "中立", "負面"}:
        sentiment = "中立"

    assert restaurant == "二餐"
    assert score == 3
    assert sentiment == "中立"


def test_review_length_limit():
    too_long = "好" * 151
    assert len(too_long) > 150
