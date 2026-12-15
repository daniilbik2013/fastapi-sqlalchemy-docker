from app.db import ProductRepository
from fastapi import APIRouter, Depends
from app.routers.dependencies import get_product_repo
from app.models import ProductCreate
from app.configs.limiter import limiter

router = APIRouter()

@router.post("/products")
@limiter.limit("10/minute")
async def create_product(data: ProductCreate, product_repo: ProductRepository = Depends(get_product_repo)):
    name = data.name
    price = data.price
    quantity = data.quantity
    
    product = await product_repo.create_product(name, price, quantity)
    if product is None:
        return {"status": "error"}
    return {"status": "ok", "product_id": product.id}

@router.get("/all_products")
@limiter.limit("60/minute")
async def get_products(product_repo: ProductRepository = Depends(get_product_repo)):
    products = await product_repo.get_all_products()
    return {"products": products}