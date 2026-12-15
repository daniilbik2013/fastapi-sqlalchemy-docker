from fastapi import FastAPI, HTTPException
from app.routers import product, order
from app.configs.limiter import limiter
from app.db.core.db_config import engine, async_sesssikn
#from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

#app.add_middleware(
    #CORSMiddleware,
    #allow_origins=["Пример: http://my_frontend:3000, или же просто * , * разрешает запросы с любых хостов и доменов"],
    #allow_credentials=False,
    #allow_methods=[*],
    #allow_headers=[*],
#)

app.include_router(order.router)
app.include_router(product.router)