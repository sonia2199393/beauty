import sqlite3
from db import init_db   # ← ВАЖНО

init_db()                # ← СОЗДАЁМ ТАБЛИЦЫ

DB_NAME = "blog.db"
conn = sqlite3.connect(DB_NAME)
conn.row_factory = sqlite3.Row

conn.executemany("""
    INSERT INTO sections (name, slug)
    VALUES (?, ?)
""", [
    ("Маникюр", "manicure"),
    ("Макияж", "makeup"),
    ("Уход за кожей", "skincare"),
    ("Уход за волосами", "haircare"),
    ("Бьюти-советы", "beauty-tips")
])

conn.commit()
conn.close()

