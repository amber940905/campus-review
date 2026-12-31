# AI 校園餐廳評論分析

## 專案介紹

本系統透過 AI 分析校園餐廳評論，自動辨識餐廳、
評分及情緒，並將結果儲存至 SQLite 資料庫，
提供各餐廳的評論統計資訊。

## 系統功能

- 新增餐廳評論
- AI 自動分析評分與情緒
- SQLite 評論資料儲存
- 餐廳評論統計與排序

## 使用技術

- Python
- Gradio
- Groq API
- SQLite

## 執行方式

1. pip install -r requirements.txt
2. 設定 GROQ_API_KEY 環境變數
3. python app.py

## 系統架構

| 檔案名稱 | 職責 |
| --- | --- |
| config.py | 系統設定、餐廳清單、情緒清單、模型名稱及資料庫名稱 |
| ai_parser.py | Groq AI 呼叫、回覆解讀及假 AI |
| repository.py | SQLite 建表、新增評論及統計查詢 |
| service.py | 評論驗證、應用邏輯、評分修正及統計排序 |
| app.py | Gradio 網頁介面及使用者互動 |
| requirements.txt | 專案所需的 Python 套件 |
| .gitignore | 排除敏感資訊、資料庫及暫存檔案 |
