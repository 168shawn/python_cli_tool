# Python Flask API

這是一個使用 Flask 框架建立的簡單 RESTful API。

## 功能

- `/`: 返回一個 "Hello, World!" 訊息。
- `/api/data`: 返回一個包含簡單資料的 JSON 物件。

## 安裝與運行

1.  **安裝依賴**：
    ```bash
    pip install -r requirements.txt
    ```

2.  **運行應用程式**：
    ```bash
    python app.py
    ```

    應用程式將在 `http://127.0.0.1:5000/` 上運行。

## API 端點

- **GET /**
    - **描述**: 返回一個歡迎訊息。
    - **回應範例**:
        ```json
        {
            "message": "Hello, World! This is a simple Flask API."
        }
        ```

- **GET /api/data**
    - **描述**: 返回一些範例資料。
    - **回應範例**:
        ```json
        {
            "name": "Manus",
            "version": "1.0",
            "description": "A simple data endpoint for demonstration."
        }
        ```

