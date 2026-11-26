"""商品服務的單元測試。"""

import pytest

from application.product_service import ProductService
from domain.product import ProductNotFoundError
from infrastructure.product_repository import ProductRepository


@pytest.fixture
def service(tmp_path) -> ProductService:
    return ProductService(ProductRepository(str(tmp_path / "products.db")))


async def test_product_create_get_list_happy_path(service) -> None:
    """情境：建立 → 取回 → 列出， 應成功且資料一致。"""
    created = await service.create_product("無線滑鼠", 129)
    fetched = await service.get_product(created.product_id)
    listed = await service.list_products()

    assert fetched.name == created.name
    assert fetched.price == 129
    assert listed == [created]


async def test_get_unknown_product_raises_domain_error(service) -> None:
    """情境：取回不存在的商品，應拋出 domain error。"""
    with pytest.raises(ProductNotFoundError):
        await service.get_product("p-does-not-exist")
