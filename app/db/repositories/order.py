from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import Product, Order
from fastapi import HTTPException
from app.config import logger

class OrderRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_order(self, product_id: int, quantity: int):
        try:
            product = await self.db.get(Product, product_id)
            if not product:
                raise HTTPException(status_code=400, detail="Товар не найден")
            if product.quantity < amount:
                raise HTTPException(status_code=400, detail="Товара на складе не хватает")
            
            product.quantity -= amount
                
            new_order = Order(product_id=product_id, amount=amount)
            self.db.add(new_order)
            try:
                await self.db.commit()
            except Exception as e:
                await self.db.rollback()
                raise HTTPException(status_code=500, detail="Ошибка при создании заказа")
            return new_order
        except Exception as e:
            await self.db.rollback()
            logger.error("Ошибка при создании заказа, текст: ", e")
            raise HTTPException(status_code=500, detail="Ошибка при создании заказа")