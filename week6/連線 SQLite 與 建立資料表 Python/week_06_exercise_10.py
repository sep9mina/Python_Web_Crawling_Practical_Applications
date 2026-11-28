import logging
import sqlite3
from pathlib import Path
import pandas as pd

# Step 0: 設定 log（對齊老師範例格式與題目指定檔名）
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(Path(__file__).with_name("week_06_exercise_10.log"), encoding="utf-8", mode="w"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("week_06_exercise_10_Quotes_select")

# Step 1: 連線 SQLite
DB_PATH = Path(__file__).with_name("quotes_sqlite.db")
conn = sqlite3.connect(DB_PATH)

# ---------------------------------------------------------
# Q1：利用 fetchone 查詢，資料表中總共幾句名言、幾位作者？
# ---------------------------------------------------------
total_quotes, total_authors = conn.execute(
    "SELECT COUNT(*), COUNT(DISTINCT author) FROM quotes"
).fetchone()
logger.info("Q1 : 共 %s 句名言、%s 位作者", total_quotes, total_authors)

# ---------------------------------------------------------
# Q2：利用 qmark style 佔位符查詢，Albert Einstein 共幾句？印出前 3 句
# ---------------------------------------------------------
einstein_rows = conn.execute(
    "SELECT quote FROM quotes WHERE author = ?",
    ("Albert Einstein",)
).fetchall()
logger.info("Q2 : Albert Einstein 共 %s 句，前 3 句：", len(einstein_rows))
for row in einstein_rows[:3]:
    logger.info("     %s", row[0][:50])  # 印出前 50 字（若要完整句子可改為 row[0]）

# ---------------------------------------------------------
# Q3：利用 for 迴圈印出，句數最多的前 5 位作者
# ---------------------------------------------------------
logger.info("Q3 : 句數最多的前 5 位作者：")
sql_q3 = """
    SELECT author, COUNT(*) AS cnt
    FROM quotes
    GROUP BY author
    ORDER BY cnt DESC
    LIMIT 5
"""
for author, cnt in conn.execute(sql_q3):
    logger.info("     %-16s %s", author, cnt)

# ---------------------------------------------------------
# Q4：利用 pd.read_sql_query 查詢出「tag 含 love」的名言共幾句？
# ---------------------------------------------------------pㄣ
df_like = pd.read_sql_query(
    "SELECT quote, tags FROM quotes WHERE tags LIKE ?",
    conn,
    params=("%love%",)
)
# 精確比對：把用分號 ; 串接的 tags 拆開，確認清單中真的有 "love" 這個獨立標籤
exact_mask = df_like["tags"].fillna("").apply(lambda t: "love" in t.split(";"))
df_exact = df_like[exact_mask]
extra_tags = df_like[~exact_mask]["tags"].tolist()

logger.info("Q4 : tags LIKE '%%love%%'：%s 句；精確比對 love：%s 句", len(df_like), len(df_exact))
logger.info("     多算的：%s", extra_tags)

conn.close()