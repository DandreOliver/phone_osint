import sqlite3
import os

os.makedirs("data", exist_ok=True)
conn = sqlite3.connect("data/osint.db")
cursor = conn.cursor()


def init_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS findings (
        id INTEGER PRIMARY KEY,
        phone TEXT,
        query TEXT,
        text TEXT,
        email TEXT,
        name TEXT,
        username TEXT,
        score INTEGER
    )
    """)
    conn.commit()


def insert_result(phone, query, text, entities, score):
    for email in entities.get("emails") or [None]:
        for name in entities.get("names") or [None]:
            for user in entities.get("usernames") or [None]:
                cursor.execute(
                    """
                INSERT INTO findings (phone, query, text, email, name, username, score)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                    (phone, query, text, email, name, user, score),
                )
    conn.commit()
