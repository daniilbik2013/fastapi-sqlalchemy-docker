from pydantic import BaseModel, Field

# Pydantic модель со значениями name - строка, мин. кол-во символов 1, макс. кол-во символов 50. price - целое число, quantity - целое число(Кол-во товаров на складе)
class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    price: int
    quantity: int

# Pydantic модель заказа, product_id (id продукта которого заказали) - целое число, amount(Кол-во продукта которого заказали) - целое число
class OrderCreate(BaseModel):
    product_id: int
    amount: int