# Мой бекенд на FastAPI, SQLAlchemy, PostgreSQL

- В данном бекенд проекте написан чистый архитектурный код с тестами, базой данных, орм и веб фреймворком

## Стек

- FastAPI
- SQLAlchemy
- Pytest
- Pydantic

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