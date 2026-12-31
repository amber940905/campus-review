from config import RESTAURANTS, SENTIMENTS, MAX_REVIEW_LENGTH

def test_config():
    assert len(RESTAURANTS) == 7
    assert len(set(RESTAURANTS)) == 7
    assert SENTIMENTS == ["正面", "中立", "負面"]
    assert MAX_REVIEW_LENGTH == 150
