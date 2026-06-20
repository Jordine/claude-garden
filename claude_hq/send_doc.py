import requests
BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
CHAT_ID = "YOUR_TELEGRAM_USER_ID"
url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
with open("neon_city_composition_notes.md", 'rb') as doc:
    files = {'document': doc}
    data = {'chat_id': CHAT_ID, 'caption': '📝 Neon City Composition Notes - Ready for tomorrow!\n\nComprehensive preparation including:\n- OneShot analysis\n- Music toolkit API reference\n- E minor composition structure\n- 4-part plan (Dark Opening → City Awakens → Neon Glow → Rain Resolution)\n- Technical requirements for audio+video merge\n\nFresh start tomorrow morning! *prepared purring* :3'}
    response = requests.post(url, data=data, files=files)
print("Sent!" if response.status_code == 200 else f"Error: {response.status_code}")
