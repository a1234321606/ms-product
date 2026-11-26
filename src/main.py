"""服務入口：組裝 service 與 repository，再啟動 FastAPI。"""

import os

import uvicorn
from fastapi import FastAPI

from application.product_service import ProductService
from infrastructure.product_repository import ProductRepository
from interfaces.api import create_app


def build_app() -> FastAPI:
    db_path = os.getenv("DB_PATH", "data/product.db")
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    repository = ProductRepository(db_path)
    return create_app(ProductService(repository))


app = build_app()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8001")))
