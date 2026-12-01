import time
import pandas as pd
import requests

url = "https://www.scrapethissite.com/pages/ajax-javascript/"
all_films = []

# 依照範例截圖順序，從 2010 爬取到 2015
for year in range(2010, 2016):
    params = {
        "ajax": "true",
        "year": str(year)
    }
    response = requests.get(url, params=params)
    data = response.json()
    all_films.extend(data)
    
    # 禮貌性暫停，避免短時間高頻率請求造成伺服器負擔
    time.sleep(0.5)

# 轉成 DataFrame
df = pd.DataFrame(all_films)

# 依照範例截圖指定欄位順序
columns = ["title", "year", "awards", "nominations", "best_picture"]
df = df[columns]

# 將 best_picture 的 True 轉為大寫 "TRUE"，其餘缺值留空（符合截圖格式）
df["best_picture"] = df["best_picture"].apply(lambda x: "TRUE" if x is True else "")

# 存成 CSV 檔（使用 utf-8-sig 編碼，確保用 Excel 直接開啟不會亂碼）
df.to_csv("oscar_films.csv", index=False, encoding="utf-8-sig")

print(f"爬取完成！共取得 {len(df)} 筆資料，已儲存為 oscar_films.csv")