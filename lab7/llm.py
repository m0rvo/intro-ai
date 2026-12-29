"""Запросы к языковой модели. Провайдер выбирается переменной LLM_PROVIDER: yandex (по умолчанию) или ollama."""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def _yandex(messages):
    key, folder = os.environ['YANDEX_API_KEY'], os.environ['YANDEX_FOLDER_ID']
    body = {
        'modelUri': f'gpt://{folder}/yandexgpt/latest',
        'completionOptions': {'stream': False, 'temperature': 0.6, 'maxTokens': '1000'},
        'messages': [{'role': m['role'], 'text': m['content']} for m in messages],
    }
    r = requests.post('https://llm.api.cloud.yandex.net/foundationModels/v1/completion',
                      headers={'Authorization': f'Api-Key {key}'}, json=body, timeout=60)
    r.raise_for_status()
    return r.json()['result']['alternatives'][0]['message']['text']

def _ollama(messages):
    r = requests.post('http://localhost:11434/api/chat',
                      json={'model': 'qwen2.5:3b', 'messages': messages, 'stream': False}, timeout=300)
    r.raise_for_status()
    return r.json()['message']['content']

def ask(messages):
    """messages: список {'role': 'user'|'assistant', 'content': str}. Возвращает текст ответа."""
    provider = os.environ.get('LLM_PROVIDER', 'yandex')
    return _yandex(messages) if provider == 'yandex' else _ollama(messages)
