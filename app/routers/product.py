from app.db import ProductRepository
from fastapi import APIRouter, Depends, Request, HTTPException
from app.routers.dependencies import get_product_repo
from app.exceptions import ProductNotFound
from app.models import ProductCreate, ProductUpdate, ProductId
from app.configs.limiter import limiter

router = APIRouter(tags=["products"])

@router.post("/products")
@limiter.limit("10/minute")
async def create_product(request: Request, data: ProductCreate, product_repo: ProductRepository = Depends(get_product_repo)):
    name = data.name
    price = data.price
    quantity = data.quantity
    
    product = await product_repo.create_product(name, price, quantity)
    if product is False:
        return {"status": "error"}
    return {"status": "ok", "product_id": product.id}

@router.delete("/products")
@limiter.limit("10/minute")
async def delete_products(request: Request, product_id: ProductId, product_repo: ProductRepository = Depends(get_product_repo)):
    delete = await product_repo.delete_product(product_id.product_id)
    if isinstance(delete, ProductNotFound):
        raise HTTPException(status_code=400, detail="Товара с данным id нету")
    elif delete is False:
        raise HTTPException(status_code=500, detail="Не удалось удалить товар")
    return {"status": "ok", "product_id": delete.id}

@router.patch("/products/{product_id}")
@limiter.limit("10/minute")
async def update_products(request: Request, update_data: ProductUpdate, product_id: int, product_repo: ProductRepository = Depends(get_product_repo)):
    update = await product_repo.update_product(product_id, update_data)
    if isinstance(update, ProductNotFound):
        raise HTTPException(status_code=400, detail="Товара с таким id нету")
    elif update is False:
        raise HTTPException(status_code=500, detail="Не удалось изменить товар")
    return {"status": "ok", "product_id": update.id}

@router.get("/products")
@limiter.limit("60/minute")
async def get_products(request: Request, product_repo: ProductRepository = Depends(get_product_repo)):
    products = await product_repo.get_all_products()
    return {"products": products}