# Мой бекенд на FastAPI, SQLAlchemy, PostgreSQL

- В данном бекенд проекте написан чистый архитектурный код с тестами, базой данных, орм и веб фреймворком fastai

## Стек

- FastAPI 0.99.0
- SQLAlchemy 2.0
- Pytest
- Pydantic v1

## Роуты
- GET
/all_products (Отдача товаров)
- POST
/products (Создание товара)
/orders (Создание заказа)

## База Данных

#### OrderRepository
Методы класса OrderRepository

- create_order<br/>
Создание заказа через SQLAlchemy - add(), get(), rollback(), commit()

#### ProductRepository
Методы класса ProductRepository:

- create_product<br/>
Создание товара через SQLAlchemy - add(), commit(), refresh(), rollback()

- get_all_products<br/>
Возврат товаров через SQLAlchemy - select()

## Запуск

1. Склонировать репозиторий
```bash
git clone "https://github.com/daniilbik2013/fastapi-backend
```

2. Установить зависимости
```bash
pip install -r requirements.txt
```
3. Запустить приложение
```bash
uvicorn app.main:app --reload
```

## Фронтенд

- По возможности допишите фронтенд. Если фронтенд написан на React, Vue, Vite и других фреймворках реккоментируйте middleware в main.py, в middleware настройте allow_origins вставя туда хост или домен сервера. Подставьте вместо значений "*" чтобы разрешить запросы с любых хостов и доменов

- Если же фронтенд написан на JavaScript реккоментировать middleware не нужно.

# LICENSE
MIT