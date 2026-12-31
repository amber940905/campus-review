
from decimal import Decimal, ROUND_HALF_UP
from config import RESTAURANTS, SENTIMENTS
from config import MAX_REVIEW_LENGTH, DB_NAME
from ai_parser import call_ai, parse_ai_response
from repository import init_db, add_review, get_statistics


def submit_review(content, ai_func=call_ai, db_name=DB_NAME):

    content = (content or "").strip()

    if not content:
        return "請輸入評論內容。"

    if len(content) > MAX_REVIEW_LENGTH:
        return "評論太長，請在 150 字以內。"

    try:
        response = ai_func(content)
        restaurant, rating, sentiment = parse_ai_response(response)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。"

    if restaurant not in RESTAURANTS:
        return "請說明是哪一間餐廳（例如：一餐、二餐、咖啡廳）。"

    try:
        rating = int(rating)
        if rating not in range(1, 6):
            rating = 3
    except (ValueError, TypeError):
        rating = 3

    if sentiment not in SENTIMENTS:
        sentiment = "中立"

    init_db(db_name)

    review_id = add_review(
        content, restaurant, rating, sentiment, db_name
    )

    return f"已收到第 {review_id} 則評論：{restaurant} {rating} 分（{sentiment}）。謝謝你的回饋！"


def restaurant_statistics(db_name=DB_NAME):

    init_db(db_name)

    records = get_statistics(db_name)

    stats = {
        restaurant: (count, average, positive)
        for restaurant, count, average, positive in records
    }

    results = []

    for restaurant in RESTAURANTS:

        count, average, positive = stats.get(
            restaurant, (0, None, 0)
        )

        if average is not None:
            average = float(
                Decimal(str(average)).quantize(
                    Decimal("0.1"),
                    rounding=ROUND_HALF_UP
                )
            )

        results.append([
            restaurant,
            count,
            average,
            positive
        ])

    results.sort(
        key=lambda row: (
            row[1] == 0,
            -(row[2] or 0),
            -row[1],
            RESTAURANTS.index(row[0])
        )
    )

    for row in results:
        row[2] = "無" if row[2] is None else f"{row[2]:.1f}"

    return results
