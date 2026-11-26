"""FastAPI 入口"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from application.product_service import ProductService
from domain.product import InvalidPriceError, InvalidProductNameError, ProductNotFoundError
from interfaces.schemas import ProductCreate, ProductOut


def create_app(repository) -> FastAPI:
    """組裝 ms-product FastAPI 應用。

    Args:
        repository: 商品存儲物件。

    Returns:
        配置完成的 FastAPI 實例。
    """
    product_service = ProductService(repository)
    app = FastAPI(title="ms-product", version="0.1.0")

    @app.exception_handler(ProductNotFoundError)
    async def on_product_not_found(_: Request, exc: ProductNotFoundError) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(InvalidPriceError)
    async def on_invalid_price(_: Request, exc: InvalidPriceError) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    @app.exception_handler(InvalidProductNameError)
    async def on_invalid_product_name(_: Request, exc: InvalidProductNameError) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    @app.get("/healthz")
    def healthz() -> dict[str, str]:
        """健康檢查。"""
        return {"status": "ok"}

    @app.get("/products", response_model=list[ProductOut])
    async def list_products() -> list[ProductOut]:
        """列出全部商品。"""
        return [ProductOut.from_domain(p) for p in await product_service.list_products()]

    @app.get("/products/{product_id}", response_model=ProductOut)
    async def get_product(product_id: str) -> ProductOut:
        """依 ID 取得商品。"""
        return ProductOut.from_domain(await product_service.get_product(product_id))

    @app.post("/products", response_model=ProductOut, status_code=201)
    async def create_product(payload: ProductCreate) -> ProductOut:
        """建立新商品。"""
        return ProductOut.from_domain(await product_service.create_product(payload.name, payload.price))

    return app
