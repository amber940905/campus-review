from service import submit_review


def fake_ai(content):
    return "未知|3|中立"


def test_unknown_restaurant(tmp_path):
    db_name = str(tmp_path / "test_reviews.db")

    result = submit_review(
        "今天吃的東西還不錯",
        ai_func=fake_ai,
        db_name=db_name
    )

    assert "請說明是哪一間餐廳" in result
    assert not (tmp_path / "test_reviews.db").exists()
