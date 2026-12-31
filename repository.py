
import sqlite3
from config import DB_NAME


def init_db(db_name=DB_NAME):
    with sqlite3.connect(db_name) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                restaurant TEXT NOT NULL,
                rating INTEGER NOT NULL,
                sentiment TEXT NOT NULL
            )
        """)


def add_review(content, restaurant, rating, sentiment,
               db_name=DB_NAME):

    with sqlite3.connect(db_name) as conn:
        cursor = conn.execute("""
            INSERT INTO reviews
            (content, restaurant, rating, sentiment)
            VALUES (?, ?, ?, ?)
        """, (content, restaurant, rating, sentiment))

        return cursor.lastrowid


def get_statistics(db_name=DB_NAME):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.execute("""
            SELECT
                restaurant,
                COUNT(*),
                AVG(rating),
                SUM(CASE WHEN sentiment = '正面'
                    THEN 1 ELSE 0 END)
            FROM reviews
            GROUP BY restaurant
        """)

        return cursor.fetchall()
