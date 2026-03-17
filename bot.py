import os
import requests
import time
import json
from datetime import datetime

# Конфигурация из переменных окружения (для безопасности)
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
TIKTOK_USERNAME = os.getenv("TIKTOK_USERNAME")  # Например: "therock"

# API endpoint (пример для TikTok API by Alex)
RAPIDAPI_HOST = "tiktok-api23.p.rapidapi.com"
RAPIDAPI_URL = f"https://{RAPIDAPI_HOST}/api/user/info?uniqueId={TIKTOK_USERNAME}"

# Файл для хранения ID последнего видео
LAST_ID_FILE = "last_video_id.txt"

def get_latest_video():
    """Получает информацию о последнем видео через RapidAPI"""
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST
    }
    response = requests.get(RAPIDAPI_URL, headers=headers)
    if response.status_code == 200:
        data = response.json()
        # Путь к данным зависит от конкретного API
        # Например, у TikTok API by Alex: data['userInfo']['stats']['videoCount'] и список видео в data['video']['itemList']
        # Нужно уточнить по документации
        videos = data.get('video', {}).get('itemList', [])
        if videos:
            latest = videos[0]  # Предполагаем, что первый - самый новый
            return {
                'id': latest['id'],
                'desc': latest['desc'],
                'createTime': latest['createTime'],
                'video_url': f"https://www.tiktok.com/@{TIKTOK_USERNAME}/video/{latest['id']}"
            }
    return None

def read_last_id():
    """Читает сохраненный ID последнего видео"""
    if os.path.exists(LAST_ID_FILE):
        with open(LAST_ID_FILE, 'r') as f:
            return f.read().strip()
    return None

def save_last_id(video_id):
    """Сохраняет ID последнего видео"""
    with open(LAST_ID_FILE, 'w') as f:
        f.write(str(video_id))

def send_telegram_message(text, video_url=None):
    """Отправляет сообщение в Telegram"""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    requests.post(url, data=data)
    # Здесь можно добавить отправку видео, если нужно

def main():
    print(f"{datetime.now()} - Проверка новых видео...")
    latest = get_latest_video()
    if not latest:
        print("Не удалось получить данные")
        return
    
    last_id = read_last_id()
    if last_id is None:
        # Первый запуск - просто сохраняем ID
        save_last_id(latest['id'])
        print(f"Сохранен первый ID: {latest['id']}")
    elif latest['id'] != last_id:
        # Новое видео!
        message = f"🎬 <b>Новое видео от @{TIKTOK_USERNAME}!</b>\n\n"
        message += f"📝 {latest['desc']}\n"
        message += f"🔗 {latest['video_url']}"
        send_telegram_message(message)
        save_last_id(latest['id'])
        print(f"Новое видео! ID: {latest['id']}")
    else:
        print("Новых видео нет")

if __name__ == "__main__":
    main()