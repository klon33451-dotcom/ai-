import requests
import schedule
import time
from transformers import pipeline
import random

# === НАСТРОЙКИ ===
BOT_TOKEN = "8522644570:AAFih_NzL-wI4S3-vnTTRJbitppyfcnDYQk"   # вставь токен бота сюда
CHANNEL_ID = "@testaiagent_30"  # например, "@my_motivation_channel"
THEME = "мотивация, успех"  # тематика постов

# === ГЕНЕРАЦИЯ ТЕКСТА ===
generator = pipeline("text-generation", model="gpt2")

def generate_post():
    prompts = [
        f"Напиши короткий мотивационный пост о {THEME}.",
        f"Создай вдохновляющий пост на тему {THEME}.",
        f"Пост для Telegram про {THEME}, стиль: спокойный и уверенный."
    ]
    prompt = random.choice(prompts)
    result = generator(prompt, max_length=120, num_return_sequences=1)
    text = result[0]["generated_text"]
    return text.strip()

# === ПУБЛИКАЦИЯ В TELEGRAM ===
def post_to_telegram():
    text = generate_post()
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHANNEL_ID, "text": text}
    requests.post(url, data=data)
    print("✅ Опубликовано:", text[:80], "...")

# === РАСПИСАНИЕ ===
schedule.every(1).hours.do(post_to_telegram)  # публикует каждые 6 часов

print("🤖 Агент запущен и работает 24/7!")
post_to_telegram()  # первый пост сразу

while True:
    schedule.run_pending()
    time.sleep(30)
