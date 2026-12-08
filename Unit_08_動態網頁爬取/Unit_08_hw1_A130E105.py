import json
import re
from bs4 import BeautifulSoup
import requests

url = "https://quotes.toscrape.com/js/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# 找到包含 var data 的 <script> 標籤
scripts = soup.find_all("script")
for script in scripts:
  if script.string and "var data =" in script.string:
    # 利用正則表達式擷取 var data = [ ... ]; 中的 JSON 陣列
    match = re.search(r"var data = (\[.*?\]);", script.string, re.DOTALL)
    if match:
      quotes_data = json.loads(match.group(1))

      # 印出第一頁全部名言、作者與標籤
      for idx, item in enumerate(quotes_data, 1):
        text = item["text"]
        author = item["author"]["name"]
        tags = ", ".join(item["tags"])
        print(f"{idx}. {text}")
        print(f"   作者：{author} | 標籤：[{tags}]\n")