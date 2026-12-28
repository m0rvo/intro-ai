# Telegram-бот с ответами от локальной модели
import asyncio, os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from llm import ask

load_dotenv()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text('Привет! Задайте вопрос.')

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    history = context.user_data.setdefault('history', [])
    history.append({'role': 'user', 'content': update.message.text})
    try:
        answer = await asyncio.to_thread(ask, history[-10:])
        history.append({'role': 'assistant', 'content': answer})
    except Exception:
        history.pop()
        answer = 'Модель сейчас недоступна.'
    await update.message.reply_text(answer[:4000] or 'Пустой ответ.')

app = Application.builder().token(os.environ['TELEGRAM_BOT_TOKEN']).build()
app.add_handler(CommandHandler('start', start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
