from app.exceptions import ProductNotFound, NotEnoughProducts
from unittest.mock import MagicMock

class FakeRepo:
    def __init__(self, product_repo):
        self.product_repo = product_repo
        self.orders = []
    
    async def create_order(self, product_id: int, amount: int):
        product = await self.product_repo.get_product(product_id)
        if not product:
            return ProductNotFound()
        elif product.quantity < amount:
            return NotEnoughProducts()
        product.quantity -= amount
        new_order = MagicMock(id=len(self.orders) + 1, product_id=product_id, amount=amount)
        self.orders.append(new_order)
        return new_order