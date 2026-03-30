import requests

# رابط الـ Webhook الخاص بك
WEBHOOK_URL = "https://discord.com/api/webhooks/1488128705032224768/xwcS_75kVfc7GTXQx2RlHadCXPZSV8qtQDxoIjXos1g4UKe5lwFiULb8duUy2zMvBnz5"

def get_free_games():
    try:
        # جلب الألعاب المجانية من API
        response = requests.get("https://www.gamerpower.com/api/giveaways?platform=pc&type=game").json()
        return response[0]
    except:
        return None

def send_to_discord():
    game = get_free_games()
    if not game: return

    payload = {
        "content": "@here",
        "embeds": [{
            "title": f"🎮 {game['title']}",
            "description": game['description'],
            "url": game['open_giveaway_url'],
            "color": 3447003,
            "image": {"url": game['image']},
            "fields": [
                {"name": "⏳ المدة", "value": "لفترة محدودة", "inline": True},
                {"name": "🖥️ المواصفات", "value": "تجدها في صفحة اللعبة", "inline": True},
                {"name": "🔗 الرابط", "value": f"[اضغط هنا]({game['open_giveaway_url']})", "inline": False}
            ]
        }]
    }
    requests.post(WEBHOOK_URL, json=payload)

if __name__ == "__main__":
    send_to_discord()
