import sqlite3
from datetime import datetime
from pathlib import Path
import requests
from bs4 import BeautifulSoup

# 1. 連線 SQLite 並建立資料表 quotes
DB_PATH = Path(__file__).with_name("quotes_sqlite.db")
conn = sqlite3.connect(DB_PATH)

conn.execute("""
    CREATE TABLE IF NOT EXISTS quotes (
        quote      TEXT PRIMARY KEY,
        author     TEXT NOT NULL,
        tags       TEXT,
        page       INTEGER,
        scraped_at TEXT
    )
""")

# 2. 爬取 Quotes to Scrape 每一頁的名言
base_url = "http://quotes.toscrape.com"
page = 1
rows = []

while True:
    url = f"{base_url}/page/{page}/"
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "html.parser")

    quote_blocks = soup.select("div.quote")
    if not quote_blocks:  # 抓不到名言代表已經超過最後一頁，結束迴圈
        break

    for block in quote_blocks:
        # 保留網頁原始引號（含彎引號 “ ” ’），後續練習 11 才會用到
        quote_text = block.select_one("span.text").get_text(strip=True)
        author = block.select_one("small.author").get_text(strip=True)
        tag_list = [t.get_text(strip=True) for t in block.select("div.tags a.tag")]
        tags_str = ";".join(tag_list)  # 多個 tag 以分號 ; 串接，無 tag 則為 ""
        scraped_at = datetime.now().isoformat(timespec="seconds")  # ISO 8601 格式

        rows.append((quote_text, author, tags_str, page, scraped_at))

    print(f"已完成第 {page} 頁爬取")
    page += 1

# 3. 寫入資料庫
conn.executemany(
    "INSERT OR IGNORE INTO quotes VALUES (?, ?, ?, ?, ?)",
    rows
)
conn.commit()
print(f"全部完成！共寫入 {len(rows)} 筆資料至 {DB_PATH.name}")

conn.close()