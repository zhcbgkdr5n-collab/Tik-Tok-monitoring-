import requests

BOT_TOKEN = "8339987467:AAEo2nKD25njvlHQRZPIjL0ZaYVTdeVcMkE"
CHAT_ID = "764321364"

# сюда вставляешь аккаунты
usernames = [
    "davidleeversus",
    "american.girl9885",
    "aistoriesherea",
    "shpkariin"
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

for username in usernames:
    try:
        url = f"https://www.tiktok.com/@{username}"
        r = requests.get(url, headers=headers)

        if '"videoId":"' in r.text:
            video_id = r.text.split('"videoId":"')[1].split('"')[0]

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
