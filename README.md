# FastAPI Warehouse API

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.99.0-009688?logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red?logo=sqlalchemy&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-passing-brightgreen?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

Мини-сервис складского учёта: товары, заказы, списание остатков.

## 📦 Стек

- **FastAPI** — веб-фреймворк
- **SQLAlchemy 2.0** — ORM (async)
- **asyncpg** — асинхронный драйвер PostgreSQL
- **PostgreSQL** — база данных
- **Pydantic v1** — валидация
- **slowapi** — rate limit
- **pytest** — тесты
- **Docker + docker-compose** — контейнеризация

## 🚀 Запуск

### Через Docker (рекомендуется)

1. Создай `.env` в корне проекта:

```env
POSTGRES_USER=<твой_пользователь>
POSTGRES_PASSWORD=<твой_пароль>
POSTGRES_DB=<имя_базы>
DB_URL=postgresql+asyncpg://<пользователь>:<пароль>@db:5432/<имя_базы>
```
2. Выполни в терминале:
```bash
docker-compose up -d
```
## 📸 Swagger UI
![Swagger](img/swagger.png)

# 🪪 License

**MIT**