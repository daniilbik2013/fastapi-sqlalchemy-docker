from fastapi import FastAPI, HTTPException
from app.routers import product, order
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.configs.limiter import limiter
from app.db.models.models import Base, Order, Product
from app.db.core.db_config import engine, async_session
from contextlib import asynccontextmanager

# Настраиваем lifespan создавая таблицы если их еще нет
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    app.state.session_maker = async_session
    try:
        yield
    finally:
        await engine.dispose()

# Передаем lifespan в app
app = FastAPI(lifespan=lifespan)
# Сохраняем limiter в app
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Импортируем роуты
app.include_router(order.router)
app.include_router(product.router)