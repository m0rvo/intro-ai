# Лабораторная работа № 7. Telegram-бот с LLM

`bot.py` принимает сообщения в Telegram и отвечает через локальную модель (`llm.py`, Ollama). История диалога хранится на пользователя, команда `/start` её очищает.

## Запуск
1. Получить токен у @BotFather.
2. Создать файл `.env` со строкой `TELEGRAM_BOT_TOKEN=токен` (в репозиторий его не загружать).
3. `pip install -r requirements.txt`, затем `python bot.py`.

Скриншоты: папка `screenshots`.

## Подключение к Yandex GPT
В `.env` (образец — `.env.example`) указываются токен бота, API-ключ и идентификатор каталога Yandex Cloud. Для локальной модели: `LLM_PROVIDER=ollama`.
