import requests

def ask(messages):
    """Отправляет историю диалога в локальную Ollama и возвращает ответ."""
    r = requests.post('http://localhost:11434/api/chat',
                      json={'model': 'qwen2.5:3b', 'messages': messages, 'stream': False}, timeout=300)
    r.raise_for_status()
    return r.json()['message']['content']
