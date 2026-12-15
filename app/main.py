from fastapi import FastAPI, HTTPException
from app.routers import product, order
from app.configs.limiter import limiter
from app.db import Base
from app.db.core.db_config import engine, async_sesssion
from contextlib import asynccontextmanager
#Реккоментируй при использовании middleware
#from fastapi.middleware.cors import CORSMiddleware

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

#app.add_middleware(
    #CORSMiddleware,
    #allow_origins=["Пример: http://my_frontend:3000, или же просто * , * разрешает запросы с любых хостов и доменов как в allow_methods"],
    #allow_credentials=False,
    #allow_methods=[*],
    #allow_headers=[*],
#)

# Импортируем роуты
app.include_router(order.router)
app.include_router(product.router)