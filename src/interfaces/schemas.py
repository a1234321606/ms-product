"""API 請求／回應 的模型。"""

from pydantic import BaseModel

from domain.product import Product


class ProductCreate(BaseModel):
    """建立商品請求。

    Fields:
        name: 商品名稱。
        price: 單價。
    """

    name: str
    price: int


class ProductOut(BaseModel):
    """商品回應模型。

    Fields:
        product_id: 商品 ID。
        name: 商品名稱。
        price: 單價。
    """

    product_id: str
    name: str
    price: int

    @classmethod
    def from_domain(cls, product: Product) -> "ProductOut":
        """將業務模型映射為API回應模型。"""
        return cls(product_id=product.product_id, name=product.name, price=product.price)
