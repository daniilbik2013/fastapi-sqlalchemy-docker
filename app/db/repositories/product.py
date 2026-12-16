from app.configs.config import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.models import Product
from app.exceptions import ProductNotFound
from app.models import ProductUpdate

class ProductRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_product(self, name: str, price: int, quantity: int):
        try:
            new_product = Product(name=name, price=price, quantity=quantity)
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
            products = await self.db.execute(select(Product))
            return products.scalars().all()
        except Exception as e:
            logger.error("Ошибка при просмотре всех товаров, текст: ", e)
            return None
    
    async def delete_product(self, product_id: int):
        product = await self.db.get(Product, product_id)
        if not product:
            return ProductNotFound()
        self.db.delete(product)
        try:
            await self.db.commit()
            await self.db.refresh(product)
        except Exception as e:
            await self.db.rollback()
            logger.error(f"Ошибка удаления товара, текст: {e}")
            return False
    
    async def update_product(self, product_id: int, data: ProductUpdate):
        product = await self.db.get(Product, product_id)
        if not product:
            return ProductNotFound()
        update_data = data.dict(exclude_unset=True)
        
        for key, value in update_data.items():
            setattr(product, key, value)
        try:
            await self.db.commit()
            await self.db.refresh(product)
            return product
        except Exception as e:
            await self.db.rollback()
            logger.error(f"Ошибка при изменении товара: {e}")
            return False