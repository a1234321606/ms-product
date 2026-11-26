"""Product的業務邏輯"""

from uuid import uuid4

from domain.product import Product


class ProductService:
    """商品目錄入口。

    Args:
        repository: 商品存儲物件。
    """

    def __init__(self, repository) -> None:
        self._repository = repository

    async def create_product(self, name: str, price: int) -> Product:
        """建立新商品。

        Args:
            name: 商品名稱。
            price: 單價。

        Returns:
            建立成功的商品(含系統生成的 ID)。
        """
        product = Product(f"p-{uuid4().hex[:8]}", name, price)
        await self._repository.add(product)
        return product

    async def get_product(self, product_id: str) -> Product:
        """取回單一商品。

        Args:
            product_id: 商品 ID。

        Returns:
            對應的商品。

        Raises:
            ProductNotFoundError: ID 不存在。
        """
        return await self._repository.get(product_id)

    async def list_products(self) -> list[Product]:
        """列出全部商品。"""
        return await self._repository.list_all()
