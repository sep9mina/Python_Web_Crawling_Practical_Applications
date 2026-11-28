import logging
import shutil
import sqlite3
from pathlib import Path

# Step 0: 設定 log（對齊老師範例格式與題目指定檔名）
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(Path(__file__).with_name("week_06_exercise_12.log"), encoding="utf-8", mode="w"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("week_06_exercise_12")

# 貼心備份：避免刪除後想重測還得重跑爬蟲
DB_PATH = Path(__file__).with_name("quotes_sqlite.db")
BACKUP_PATH = Path(__file__).with_name("quotes_sqlite_before_delete.db")
if DB_PATH.exists() and not BACKUP_PATH.exists():
    shutil.copy(DB_PATH, BACKUP_PATH)

# Step 1: 連線 SQLite
conn = sqlite3.connect(DB_PATH)

# ---------------------------------------------------------
# Q1：刪除 tag 含 paraphrased 的名言，並記錄刪除前與刪除筆數
# ---------------------------------------------------------
# 1. 先查詢刪除前的總資料筆數
before_count = conn.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
logger.info("刪除前資料總筆數：%s 筆", before_count)

# 2. 執行刪除（例如第 8 列 Thomas A. Edison 的 edison;failure;inspirational;paraphrased）
cur = conn.execute(
    "DELETE FROM quotes WHERE tags LIKE ?",
    ("%paraphrased%",)
)
conn.commit()
deleted_count = cur.rowcount

# 3. 查詢刪除後的剩餘筆數做雙重確認
after_count = conn.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
logger.info("Q1 刪除完成（tag 含 paraphrased）：共刪除了 %s 筆資料，剩餘 %s 筆", deleted_count, after_count)

conn.close()