"""商品模型。"""

from dataclasses import dataclass


class InvalidProductNameError(Exception):
    """商品名為空(空字串或純空白)。"""


class InvalidPriceError(Exception):
    """商品價格為負值。"""


class ProductNotFoundError(Exception):
    """商品 ID 不存在。"""


@dataclass(frozen=True)
class Product:
    """目錄中販售的商品。

    Args:
        product_id: 商品唯一識別，例如 ``p-9f2c1a``。
        name: 商品名稱。
        price: 單價，不可為負。
    """

    product_id: str
    name: str
    price: int

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise InvalidProductNameError(f"商品名稱不可為空：{self.name!r}")
        if self.price < 0:
            raise InvalidPriceError(f"price 不可為負：{self.price}")
