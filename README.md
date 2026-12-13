# 5-nd-lesson
# Task Manager API

Простой REST API для управления задачами на FastAPI, где данные хранятся в памяти (словарь).

## Зависимости

- Python 3.8+
- FastAPI
- Pydantic (входит в состав FastAPI)
- Uvicorn

Установка:

    pip install "fastapi[standart]"

## Запуск

    fastapi dev Fastapi.py

Сервер: http://127.0.0.1:8000
Документация: http://127.0.0.1:8000/docs и http://127.0.0.1:8000/redoc

## Модели данных

### Status
- todo
- in_progress
- done

### Priority
- low
- medium
- high

При обращении к несуществующему ID возвращается 404 с сообщением "Задача не найдена".
