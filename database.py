import sqlite3
import os

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect("data/prices.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS favorites(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT,
    price TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()


def add_favorite(item):
    cursor.execute(
        "INSERT OR IGNORE INTO favorites(item) VALUES(?)",
        (item,)
    )
    conn.commit()


def get_favorites():
    cursor.execute("SELECT item FROM favorites ORDER BY item")
    return cursor.fetchall()


def add_history(item, price="-"):
    cursor.execute(
        "INSERT INTO history(item,price) VALUES(?,?)",
        (item, price)
    )
    conn.commit()


def get_history():
    cursor.execute("""
        SELECT item,price,created_at
        FROM history
        ORDER BY id DESC
        LIMIT 50
    """)
    return cursor.fetchall()