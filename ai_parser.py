
import os
from groq import Groq
from dotenv import load_dotenv
from config import RESTAURANTS, SENTIMENTS, MODEL_NAME

load_dotenv()


def get_api_key():
    try:
        from google.colab import userdata
        return userdata.get("GROQ_API_KEY")
    except Exception:
        return os.getenv("GROQ_API_KEY")


def call_ai(review):
    client = Groq(api_key=get_api_key())

    prompt = f"""
    請分析以下校園餐廳評論。

    餐廳：{', '.join(RESTAURANTS)}
    評分：1至5的整數
    情緒：{', '.join(SENTIMENTS)}

    如果無法辨識餐廳，請填寫未知。
    評論同時有優點和缺點時，情緒判為中立。
    只回傳一行，格式如下：
    餐廳|評分|情緒

    評論：{review}
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


def parse_ai_response(response):
    parts = response.strip().split("|")

    if len(parts) != 3:
        return "未知", "", "未知"

    restaurant, rating, sentiment = [
        part.strip() for part in parts
    ]

    if restaurant not in RESTAURANTS:
        restaurant = "未知"

    if sentiment not in SENTIMENTS:
        sentiment = "未知"

    return restaurant, rating, sentiment


def fake_ai(review):
    return "二餐|4|正面"
