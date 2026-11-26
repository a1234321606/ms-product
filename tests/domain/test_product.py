"""Product 模型測試。"""

import pytest

from domain.product import InvalidPriceError, InvalidProductNameError, Product


def test_product_creates_with_valid_values() -> None:
    """情境：使用有效值建立 Product，應成功。"""
    product = Product("p-001", "機械式鍵盤", 350)

    assert product.product_id == "p-001"
    assert product.name == "機械式鍵盤"
    assert product.price == 350


@pytest.mark.parametrize("name", ["", "   "])
def test_product_rejects_blank_name(name: str) -> None:
    """情境：空白名稱 → InvalidProductNameError。"""
    with pytest.raises(InvalidProductNameError):
        Product("p-001", name, 100)


def test_product_rejects_negative_price() -> None:
    """情境：負價格 → InvalidPriceError。"""
    with pytest.raises(InvalidPriceError):
        Product("p-001", "鍵盤", -1)
