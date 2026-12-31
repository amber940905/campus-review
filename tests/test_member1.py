from service import submit_review
from repository import get_statistics


def fake_ai(content):
    return "二餐|4|正面"


def test_submit_review_success(tmp_path):
    db_name = str(tmp_path / "test_reviews.db")

    result = submit_review(
        "二餐的餐點很好吃",
        ai_func=fake_ai,
        db_name=db_name
    )

    assert "已收到" in result
    assert "二餐" in result
    assert "4 分" in result
    assert "正面" in result

    records = get_statistics(db_name)
    assert records == [("二餐", 1, 4.0, 1)]
