import logging
import sqlite3
from pathlib import Path

# Step 0: 設定 log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(Path(__file__).with_name("demo.log"), encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("demo")

# Step 1: 連線 SQLite
DB_PATH = Path(__file__).with_name("books_demo.db")
conn = sqlite3.connect(DB_PATH)
logger.info("已連線 SQLite：%s", DB_PATH.name)

# Step 2: 建立資料表 books
conn.execute("""
    CREATE TABLE IF NOT EXISTS books (
        url    TEXT PRIMARY KEY,
        title  TEXT NOT NULL,
        price  REAL,
        rating INTEGER
    )
""")
logger.info("已建立資料表 books")

# Step 3: 寫入資料表
BOOKS = [  # (url, title, price, rating)
    ("catalogue/a-light-in-the-attic_1000/index.html", "A Light in the Attic", 51.77, 3),
    ("catalogue/tipping-the-velvet_999/index.html", "Tipping the Velvet", 53.74, 1),
    ("catalogue/soumission_998/index.html", "Soumission", 50.10, 1),
    ("catalogue/sharp-objects_997/index.html", "Sharp Objects", 47.82, 4),
    ("catalogue/sapiens-a-brief-history-of-humankind_996/index.html", "Sapiens: A Brief History of Humankind", 54.23, 5),
]

conn.executemany(
    "INSERT OR IGNORE INTO books VALUES (?, ?, ?, ?)",
    BOOKS
)
conn.commit()
logger.info("已寫入資料表 books")

conn.close()