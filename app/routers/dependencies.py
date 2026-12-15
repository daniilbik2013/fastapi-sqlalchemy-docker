from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import OrderRepository, ProductRepository

# Отдача сессии в OrderRepository
async def get_order_repo(request: Request):
    # Достаем сессию из Request (Сессия задавалась в lifespan)
    session_maker = request.app.state.session_maker
    async with session_maker() as session:
        order_repo = OrderRepository(session)
        # Закрываем сессию после запроса
        yield order_repo

# Отдача сессии в ProductRepository
async def get_product_repo(request: Request):
    session_maker = request.app.state.session_maker
    async with session_maker() as session:
        product_repo = ProductRepository(session)
        # Закрываем сессию после запроса
        yield product_repo

# Отдача сессии
async def get_db(request: Request):
    session_maker = request.app.state.session_maker
    async with session_maker() as session:
        # Закрываем сессию после окончания ее работы
        yield session