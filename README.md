# Challenge Gateway

Агрегатор хакатонов, олимпиад и технологических соревнований.

## Стек технологий
* **Backend:** FastAPI, Pydantic 2.0
* **База данных:** SQLite (для локальной разработки), асинхронный движок SQLAlchemy + aiosqlite
* **Миграции:** Alembic
* **Аутентификация:** JWT + bcrypt
* **Мониторинг / Тестирование:** k6

## Установка и запуск

1. Создайте виртуальное окружение:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Запустите миграции (база SQLite создастся автоматически):
```bash
alembic upgrade head
```

4. Запустите сервер:
```bash
uvicorn app.main:app --reload
```

## Документация API
Доступна по адресу: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Нагрузочное тестирование (k6)
Убедитесь, что k6 установлен (`brew install k6` на Mac). Запустите тест:
```bash
k6 run k6_test.js
```
# Challenge-gateway
