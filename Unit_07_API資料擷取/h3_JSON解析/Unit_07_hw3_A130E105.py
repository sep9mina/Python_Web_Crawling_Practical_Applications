import datetime
import sqlite3
import time
import requests

url = "https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json"
db_name = "youbike.db"

# 1. 建立 SQLite 連線與 snapshots 資料表
conn = sqlite3.connect(db_name)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS snapshots (
    sno TEXT,
    mday TEXT,
    sna TEXT,
    sarea TEXT,
    total INTEGER,
    sbi INTEGER,
    bemp INTEGER,
    fetched_at TEXT
)
""")
conn.commit()

# 2. 每 30 秒抓一次，共抓 3 分鐘（6 次迴圈）
total_runs = 6
interval_seconds = 30

for i in range(total_runs):
    fetched_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{i+1}/{total_runs}] 正在抓取資料 ({fetched_at})...")
    
    response = requests.get(url)
    stations = response.json()
    
    # 整理成符合 snapshots 欄位的資料列
    rows = []
    for st in stations:
        rows.append((
            st.get("sno"),
            st.get("mday"),
            st.get("sna"),
            st.get("sarea"),
            st.get("Quantity"),
            st.get("available_rent_bikes"),
            st.get("available_return_bikes"),
            fetched_at
        ))
    
    # 批次寫入 SQLite 資料表
    cursor.executemany("""
        INSERT INTO snapshots (sno, mday, sna, sarea, total, sbi, bemp, fetched_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)
    conn.commit()
    
    print(f"   -> 已成功寫入 {len(rows)} 筆站點資料。")
    
    # 最後一次抓完不需再等 30 秒
    if i < total_runs - 1:
        time.sleep(interval_seconds)

conn.close()
print("全部完成！資料庫已儲存為 youbike.db")