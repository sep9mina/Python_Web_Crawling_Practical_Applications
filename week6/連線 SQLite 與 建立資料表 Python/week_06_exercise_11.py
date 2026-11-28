import sqlite3
import logging
import shutil
import os

# 0. 貼心小動作：先自動備份一份資料庫，避免改錯無法還原
db_file = "quotes_sqlite.db"
backup_file = "quotes_sqlite_backup.db"
if os.path.exists(db_file) and not os.path.exists(backup_file):
    shutil.copy(db_file, backup_file)

# 1. 設定 Logging 輸出至 week_06_exercise_11.log
logging.basicConfig(
    filename="week_06_exercise_11.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
    filemode="w"  # 每次執行覆寫舊紀錄；若要保留歷史紀錄可改為 "a"
)

# 2. 連線至資料庫並執行更新
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

try:
    # ---------------------------------------------------------
    # Q1：將沒有 tag 的名言，tags 欄位改成 NULL
    # ---------------------------------------------------------
    # 使用 TRIM(tags) = '' 可同時抓出空字串與只包含空白的欄位
    sql_q1 = """
    UPDATE quotes
    SET tags = NULL
    WHERE TRIM(tags) = '';
    """
    cursor.execute(sql_q1)
    q1_count = cursor.rowcount
    logging.info(f"Q1 完成：將沒有 tag 的資料改為 NULL，共更新了 {q1_count} 筆資料。")
    print(f"Q1 更新筆數：{q1_count}")

    # ---------------------------------------------------------
    # Q2：將有彎引號 ’ 的名言，統一改成直引號 '
    # ---------------------------------------------------------
    # 在 SQL 字串中，單引號 ' 需要寫成兩個單引號 '' 來跳脫
    sql_q2 = """
    UPDATE quotes
    SET quote = REPLACE(quote, '’', '''')
    WHERE quote LIKE '%’%';
    """
    cursor.execute(sql_q2)
    q2_count = cursor.rowcount
    logging.info(f"Q2 完成：將彎引號 ’ 替換為直引號 '，共更新了 {q2_count} 筆資料。")
    print(f"Q2 更新筆數：{q2_count}")

    # 確認寫入變更
    conn.commit()

except Exception as e:
    conn.rollback()
    logging.error(f"更新過程發生錯誤：{e}")
    print(f"發生錯誤：{e}")

finally:
    conn.close()