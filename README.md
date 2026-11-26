# ms-product — 商品目錄微服務

[microservice 授課 POC](https://github.com/a1234321606/ms-bootstrap)(三 repo 結構)之一。
負責商品目錄：建立／依 ID 取回／列出。它是 [ms-order](https://github.com/a1234321606/ms-order)
的**下游資料來源**：order 服務下單時會透過 HTTP 來本服務查價格。

技術棧：uv + Python 3.13 + FastAPI，DDD分層。

## Quick start

```bash
# 建立 .venv 並安裝全部依賴(含 dev)
uv sync

# 設定VSCode自動執行`source .venv/bin/activate`
`Ctrl+Shift+P` / `Cmd+Shift+P` → search for `Python: Select Interpreter` → choose the one in this project:
Ex: `Python 3.13.5 (ms-product) ./.venv/bin/python`

 # 啟動服務(port 8001)
python src/main.py
```

另開一個 terminal 驗收：

```bash
# 確認服務已啟動
curl localhost:8001/healthz

# 新增產品，名稱: 機械式鍵盤，價格: 350
curl localhost:8001/products -H 'Content-Type: application/json' -d '{"name":"機械式鍵盤","price":350}'

# 列出所有產品
curl localhost:8001/products
```

## API

 Method | Path             | 說明
--------|------------------|--------------------------------
 GET    | `/healthz`       | 健康檢查(compose healthcheck 用)
 GET    | `/products`      | 列出全部商品
 GET    | `/products/{id}` | 商品詳情(不存在 → 404)
 POST   | `/products`      | 建立商品(201；空名/負價 → 400)

## DDD 分層

```
src/
├── domain/          # 業務的概念、規則定義
├── application/     # 完整業務邏輯
├── infrastructure/  # 處理外部服務，ex: DB, FS, 3rd-party API, queue, etc.
└── interfaces/      # 處理外部請求，即FastAPI入口
```

依賴方向：`interfaces → application / infrastructure → domain`；domain 不依賴任何人。

## 測試

```bash
# 執行所有測試
pytest

# 執行特定名稱的測試
pytest -k test_function_name
```

## Docker

```bash
# 編譯docker映像檔
docker build -t ms-product .

# 啟動docker服務
docker run --rm -p 8001:8001 ms-product
```

或直接到 [ms-bootstrap](https://github.com/a1234321606/ms-bootstrap) 用 docker compose 一鍵啟動整套。

## 相關 repo

- [ms-order](https://github.com/a1234321606/ms-order) — 下遊訂單微服務
- [ms-bootstrap](https://github.com/a1234321606/ms-bootstrap) — 課程主入口
