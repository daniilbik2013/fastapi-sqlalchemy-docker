from fastapi import APIRouter, Depends
from app.models import OrderCreate
from app.db import OrderRepository
from app.exceptions import NotEnoughProducts, ProductNotFound
from app.routers.dependencies import get_order_repo
from app.configs.limiter import limiter

router = APIRouter()

@router.post("/orders")
@limiter.limit("10/minute")
async def create_order(order_repo: OrderRepository = Depends(get_order_repo), data: OrderCreate):
    order = await order_repo.create_order(data.product_id, data.amount)
    if isinstance(order, NotEnoughProducts):
        raise HTTPException(status_code=400, detail="Товара на складе не хватает")
    elif isinstance(order, ProductNotFound):
        raise HTTPException(status_code=400, detail="Товар на складе отсуствует")
    return {"status": "ok", "order_id": order.id}