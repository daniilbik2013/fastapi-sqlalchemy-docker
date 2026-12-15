from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    price: int
    quantity: int

class OrderCreate(BaseModel):
    product_id: int
    amount: int