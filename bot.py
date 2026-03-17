import requests
import json
import os

BOT_TOKEN = "8339987467:AAEo2nKD25njvlHQRZPIjL0ZaYVTdeVcMkE"
CHAT_ID = "764321364"

usernames = [
    "davidleeversus",
    "american.girl9885",
    "aistoriesherea",
    "shpkariin"
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

FILE_NAME = "last_videos.json"

# создаём файл если его нет
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump({}, f)

# загружаем старые данные
with open(FILE_NAME, "r") as f:
    last_videos = json.load(f)

for username in usernames:
    try:
        url = f"https://www.tiktok.com/@{username}"
        r = requests.get(url, headers=headers)

        if '"videoId":"' in r.text:
            video_id = r.text.split('"videoId":"')[1].split('"')[0]

            # проверка на новое видео
            if username not in last_videos or last_videos[username] != video_id:

                last_videos[username] = video_id

                link = f"https://www.tiktok.com/@{username}/video/{video_id}"

                requests.get(
                    f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                    params={
                        "chat_id": CHAT_ID,
                        "text": f"🔥 Новое видео у @{username}:\n{link}"
                    }
                )

    except Exception as e:
        print(f"Ошибка у {username}: {e}")

# сохраняем обновления
with open(FILE_NAME, "w") as f:
    json.dump(last_videos, f)
