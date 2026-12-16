from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.models import Product, Order
from fastapi import HTTPException
from app.exceptions import NotEnoughProducts, ProductNotFound
from app.configs.config import logger

class OrderRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_order(self, product_id: int, amount: int):
        product = await self.db.get(Product, product_id)
        if not product:
            return ProductNotFound()
        elif product.quantity < amount:
            return NotEnoughProducts()
            
        product.quantity -= amount
                
        new_order = Order(product_id=product_id, amount=amount)
        self.db.add(new_order)
        try:
            await self.db.commit()
            await self.db.refresh(new_order)
            return new_order
        except Exception as e:
            await self.db.rollback()
            logger.error(f"Ошибка при создании задачи: {e}")
            return False
