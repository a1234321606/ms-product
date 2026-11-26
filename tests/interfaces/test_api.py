"""FastAPI 測試"""

import httpx
import pytest

from infrastructure.product_repository import ProductRepository
from interfaces.api import create_app
from main import app as main_built_app


@pytest.fixture
def repository(tmp_path) -> ProductRepository:
    """建立測試用的商品存儲物件"""
    return ProductRepository(str(tmp_path / "products.db"))


@pytest.fixture
async def app_client(repository):
    """建立測試用的 FastAPI 客戶端"""
    transport = httpx.ASGITransport(app=create_app(repository))
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        yield client


@pytest.fixture
def main_app():
    """建立 main.py 組裝的 FastAPI 實例，供測試使用。"""
    return main_built_app


@pytest.fixture
async def created_product(app_client):
    """建立一筆測試用商品。"""
    response = await app_client.post("/products", json={"name": "機械式鍵盤", "price": 350})
    return response.json()


async def test_healthz(app_client) -> None:
    """情境：服務存活。"""
    response = await app_client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_create_product_201_happy_path(app_client) -> None:
    """情境：合法輸入 → 201，回傳建立的商品內容。"""
    response = await app_client.post("/products", json={"name": "機械式鍵盤", "price": 350})

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "機械式鍵盤"
    assert body["price"] == 350
    assert body["product_id"].startswith("p-")


async def test_create_product_400_empty_name(app_client) -> None:
    """情境：名稱空白 → 400。"""
    response = await app_client.post("/products", json={"name": "   ", "price": 100})

    assert response.status_code == 400


async def test_create_product_400_negative_price(app_client) -> None:
    """情境：負值價格 → 400。"""
    response = await app_client.post("/products", json={"name": "機械式鍵盤", "price": -5})

    assert response.status_code == 400


async def test_get_product_200_saved(app_client, created_product) -> None:
    """情境：只能取回已建立的內容，與存檔一致。"""
    response = await app_client.get(f"/products/{created_product['product_id']}")

    assert response.status_code == 200
    assert response.json() == created_product


async def test_get_product_404_unknown_id(app_client) -> None:
    """情境：不存在的 ID → 404。"""
    response = await app_client.get("/products/p-nope")

    assert response.status_code == 404


async def test_list_products_200_lists_saved(app_client, created_product) -> None:
    """情境：列出全部 → 只含已建立的那一筆。"""
    response = await app_client.get("/products")

    assert response.status_code == 200
    assert response.json() == [created_product]


async def test_main_entrypoint_smoke(main_app) -> None:
    """情境： main.py 組裝的 FastAPI 實例可正常啟動。"""
    transport = httpx.ASGITransport(app=main_app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/healthz")

    assert response.status_code == 200
