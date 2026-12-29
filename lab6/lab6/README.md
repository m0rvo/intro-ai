# Лабораторная работа № 6. Flask-приложение с LLM

Приложение на Flask: `app.py` (контроллер), `models.py` (модель БД, SQLAlchemy), `llm.py` (запрос к Ollama), `templates/index.html` (шаблон). История чата хранится в SQLite.

## Запуск
    pip install -r requirements.txt
    python app.py
Открыть http://127.0.0.1:5000. Скриншоты: папка `screenshots`.

## Подключение к Yandex GPT
Создать файл `.env` по образцу `.env.example` (API-ключ из Yandex AI Studio и идентификатор каталога). Для локальной модели вместо этого указать `LLM_PROVIDER=ollama`.
