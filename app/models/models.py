from pydantic import BaseModel, Field

# Pydantic модель со значениями name - строка, мин. кол-во символов 1, макс. кол-во символов 50. price - целое число, quantity - целое число(Кол-во товаров на складе)
class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    price: int = Field(gt=0)
    quantity: int = Field(gt=0)

# Pydantic модель заказа, product_id (id продукта которого заказали) - целое число, amount(Кол-во нужных продуктов в заказе) - целое число
class OrderCreate(BaseModel):
    product_id: int
    amount: int = Field(gt=0)

# Pydantic модель принимающая product_id (id продукта) - целое число , для валидации входящих данных
class ProductId(BaseModel):
    product_id: int

# Pydantic модель принимающая значения для обновления товара которая принимает список входящих изменяемых значений
class ProductUpdate(BaseModel):
    update_data: dict