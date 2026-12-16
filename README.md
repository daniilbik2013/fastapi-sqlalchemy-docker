# FastAPI Backend — Mini Warehouse API

Мини-сервис складского учёта: товары, заказы, списание остатков.

## Стек
- FastAPI 0.99.0
- SQLAlchemy 2.0 (async) + asyncpg
- PostgreSQL (Neon)
- Pydantic v1
- slowapi (rate limit)
- pytest (тесты)

## Запуск
1. ```bash
   git clone "https://github.com/daniilbik2013/fastapi-backend"```
3. ```bash
   pip install -r requirements.txt```
5. ```bash
   uvicorn app.main:app```
7. Swagger: http://127.0.0.1:8000/docs

## Эндпоинты
- `POST /products` — создать товар
- `GET /products` — список товаров
- `POST /orders` — создать заказ (проверяет остаток)
- `PATCH /products/{id}` — обновить товар
- `DELETE /products/{id}` — удалить товар

## Тесты
`pytest` — 3 теста

## Архитектура
- `app/routers` — роуты
- `app/db/repositories` — репозитории (SQLAlchemy)
- `app/db/models` — модели
- `app/exceptions` — доменные исключения
- `tests/` — тесты + `FakeRepo`

## Swagger

![Swagger](img/swagger.png)
