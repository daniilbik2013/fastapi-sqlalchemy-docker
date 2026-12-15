from app.config import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Product

class ProductRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_product(self, name: str, price: int, amount: int):
        try:
            new_product = Product(name=name, price=price, amount=amount)
            self.db.add(new_product)
            await self.db.commit()
            await self.db.refresh(new_product)
            return new_product
        except Exception as e:
            await self.db.rollback()
            logger.error("Ошибка при создании товара, текст: ", e)
            return None
    
    async def get_all_products(self):
        try:
            stmt = Product(select).all()
            products = await self.db.execute(stmt)
            return products
        except Exception as e:
            logger.error("Ошибка при просмотре всех товаров, текст: ", e)
            return None