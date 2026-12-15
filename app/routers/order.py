from fastapi import APIRouter, Depends
from app.models import OrderCreate
from app.db import OrderRepository
from app.dependencies import get_order_repo

router = APIRouter()

@router.post("/orders")
async def create_order(order_repo: OrderRepository = Depends(get_order_repo), data: OrderCreate):
    order = await order_repo.create_order(data.product_id, data.amount)
    return {"status": "ok", "order_id": order.id}