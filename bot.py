import requests

BOT_TOKEN = "TOKEN"
CHAT_ID = "CHAT_ID"

username = "tiktok_username"

url = f"https://www.tiktok.com/@{username}"

r = requests.get(url)

if '"videoId":"' in r.text:
    video_id = r.text.split('"videoId":"')[1].split('"')[0]

    link = f"https://www.tiktok.com/@{username}/video/{video_id}"

    requests.get(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        params={
            "chat_id": CHAT_ID,
            "text": f"Новое видео:\n{link}"
        }
    )
