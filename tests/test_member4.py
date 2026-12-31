from service import submit_review
from repository import get_statistics


def fake_ai(content):
    return "一餐|4|不明情緒"


def test_invalid_sentiment_fallback(tmp_path):
    db_name = str(tmp_path / "test_reviews.db")

    result = submit_review(
        "一餐的餐點還不錯",
        ai_func=fake_ai,
        db_name=db_name
    )

    assert "已收到" in result
    assert "中立" in result

    records = get_statistics(db_name)
    assert records == [("一餐", 1, 4.0, 0)]
