from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy import String, Integer, ForeignKey

class Base(DeclarativeBase):
    pass

# Описание таблицы Product и ее колонок
class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column(Integer)
    quantity: Mapped[int] = mapped_column(Integer, default=True)

# Описание таблицы Order и ее колонок
class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    product_id: Mapped[Product] = mapped_column(ForeignKey("products.id"))
    amount: Mapped[int] = mapped_column(Integer)