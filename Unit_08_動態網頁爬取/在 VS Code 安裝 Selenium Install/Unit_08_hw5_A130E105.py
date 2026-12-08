import csv
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. 啟動 Chrome 瀏覽器並前往中央氣象署縣市預報頁面
driver = webdriver.Chrome()
driver.get("https://www.cwa.gov.tw/V8/C/W/County/County.html?CID=63")

# 2. 等待頁面標題「縣市預報」與溫度文字載入完成
wait = WebDriverWait(driver, 15)
wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), '縣市預報')]")))
wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".tem-C")))

# 3. 擷取縣市名稱（例如：臺北市）
city_title = driver.find_element(By.CSS_SELECTOR, "h2.main-title").text
city = city_title.replace("縣市預報 -", "").strip()

# 4. 找出包含 .tem-C 的三張時段預報卡片（往上一層找 li 容器）
temp_elements = driver.find_elements(By.CSS_SELECTOR, ".tem-C")[:3]

results = []

for temp_el in temp_elements:
    # 從溫度元素往上找所屬的整張卡片 (li 或 div)
    card = temp_el.find_element(By.XPATH, "./ancestor::li[1]")
    
    # 將卡片內的所有文字依換行切開，去除空白行
    lines = [line.strip() for line in card.text.split("\n") if line.strip()]
    
    # 卡片文字順序通常為：['今日白天', '25 - 31°C', '60%', '舒適至悶熱']
    period = lines[0] if len(lines) > 0 else ""
    temp = temp_el.text.strip()
    comfort = lines[-1] if len(lines) > 1 else ""
    
    results.append([city, period, temp, comfort])

# 5. 關閉瀏覽器
driver.quit()

# 6. 儲存至程式所在目錄的 cwa_county_forecast.csv
script_dir = os.path.dirname(os.path.abspath(__file__))
filepath = os.path.join(script_dir, "cwa_county_forecast.csv")

with open(filepath, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["縣市", "時段", "溫度", "體感描述"])
    writer.writerows(results)

print(f"爬取完成，共 {len(results)} 筆資料，已儲存至：{filepath}")
for row in results:
    print(row)