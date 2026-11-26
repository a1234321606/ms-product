"""商品的存儲。"""

import aiosqlite

from domain.product import Product, ProductNotFoundError

_SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL
);
"""


class ProductRepository:
    """DB的商品存儲。"""

    def __init__(self, db_path: str) -> None:
        self._db_path = db_path

    async def _connect(self) -> aiosqlite.Connection:
        """開啟連線並確保表存在；呼叫端負責 close。"""
        db = await aiosqlite.connect(self._db_path)
        await db.execute(_SCHEMA)
        return db

    async def add(self, product: Product) -> None:
        db = await self._connect()
        try:
            await db.execute(
                "INSERT INTO products (product_id, name, price) VALUES (?, ?, ?)",
                (product.product_id, product.name, product.price),
            )
            await db.commit()
        finally:
            await db.close()

    async def get(self, product_id: str) -> Product:
        db = await self._connect()
        try:
            cursor = await db.execute(
                "SELECT product_id, name, price FROM products WHERE product_id = ?",
                (product_id,),
            )
            row = await cursor.fetchone()
            await cursor.close()
        finally:
            await db.close()
        if row is None:
            raise ProductNotFoundError(f"商品 {product_id!r} 不存在")
        return Product(*row)

    async def list_all(self) -> list[Product]:
        db = await self._connect()
        try:
            cursor = await db.execute("SELECT product_id, name, price FROM products")
            rows = await cursor.fetchall()
            await cursor.close()
        finally:
            await db.close()
        return [Product(*row) for row in rows]
