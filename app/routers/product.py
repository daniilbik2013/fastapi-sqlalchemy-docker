from app.db import ProductRepository
from fastapi import APIRouter, Depends
from app.dependencies import get_product_repo
from app.models import ProductCreate

router = APIRouter()

@router.post("/products")
async def create_product(data: ProductCreate, product_repo: ProductRepository = Depends(get_product_repo)):
    name = data.name
    price = data.price
    quantity = data.quantity
    
    product = await product_repo.create_product(name, price, quantity)
    if product is None:
        return {"status": "error"}
    return {"status": "ok", "product_id": product.id}

@router.get("/all_products")
async def get_products(product_repo: ProductRepository):
    products = await product_repo.get_all_products()
    return {"products": products}