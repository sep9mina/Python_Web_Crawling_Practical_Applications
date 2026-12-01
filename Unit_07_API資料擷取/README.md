## 查看網站根目錄的
#### https://www.scrapethissite.com/robots.txt
<img width="379" height="134" alt="image" src="https://github.com/user-attachments/assets/f2a197cf-1e33-472f-b1f3-13cec9a65a4c" />
#### 明確禁止爬取的路徑：/lessons/ 與 /faq/（針對所有爬蟲 User-agent: *）。

## 網頁 API 網址的 params 有哪些?
### 在該網頁點擊年份（例如 2015）載入電影資料時，透過瀏覽器開發者工具（F12）切換至 Network（網路） 分頁並篩選 Fetch/XHR，可以觀察到實際發送請求的 API 網址格式為：
#### https://www.scrapethissite.com/pages/ajax-javascript/?ajax=true&year=2015
<img width="1184" height="383" alt="未命名" src="https://github.com/user-attachments/assets/af78529a-a0b6-4af3-9495-4af332cdf80e" />
<img width="876" height="349" alt="image" src="https://github.com/user-attachments/assets/408fa850-4e73-42a6-8bfe-efb4026c7ae6" />

