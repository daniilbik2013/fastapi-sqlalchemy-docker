from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.db import Base
import os
from dotenv import load_dotenv

load_dotenv()

# Создание "пула" соединений
engine = create_async_engine(
  os.getenv("DB_URL"),
  echo=False,
  pool_size=10,
  max_overflow=20,
  pool_pre_ping=True,
  pool_recycle=300,
)

# Создание генератора сессий
async_session = async_sessionmaker(
  engine,
  class_=AsyncSession,
  expire_on_commit=False
)