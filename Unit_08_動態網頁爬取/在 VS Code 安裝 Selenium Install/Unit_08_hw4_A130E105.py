import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. 啟動 Chrome 瀏覽器並前往目標網址
driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/js/")

# 等待 JavaScript 動態載入完成
time.sleep(2)

# 2. 找出頁面上所有的名言區塊 (<div class="quote">)
quote_blocks = driver.find_elements(By.CLASS_NAME, "quote")

results = []

# 3. 逐一解析每個區塊中的名言、作者與標籤
for block in quote_blocks:
    # 擷取名言文字
    text = block.find_element(By.CLASS_NAME, "text").text
    
    # 擷取作者名稱
    author = block.find_element(By.CLASS_NAME, "author").text
    
    # 擷取該區塊內的所有標籤元素，並用全形分號「；」串接
    tag_elements = block.find_elements(By.CLASS_NAME, "tag")
    tags = "；".join([tag.text for tag in tag_elements])
    
    results.append([text, author, tags])

# 4. 關閉瀏覽器
driver.quit()

# 5. 寫入 CSV 檔案（使用 utf-8-sig 避免 Excel 開啟中文或特殊符號亂碼）
filename = "unit_08_quotes_js_page_1.csv"
with open(filename, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    # 寫入欄位標題
    writer.writerow(["名言", "作者", "標籤"])
    # 寫入所有爬取資料
    writer.writerows(results)

print(f"爬取完成，共 {len(results)} 筆資料，已儲存至 {filename}")