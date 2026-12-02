import os
import threading
import time
import urllib.request
from flask import Flask
import telebot
from telebot import types

BOT_TOKEN = "9162722553:AAF3o9shLj0mKzEpqhU1qy2PVJ2e8NZrINo".strip()
RENDER_URL = "https://sizning-bot.onrender.com".strip()
WEBAPP_URL = "https://sizning-github.github.io/".strip()

bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)


@app.route("/")
def index():
    return "OK"


def keep_alive():
    time.sleep(15)
    while True:
        try:
            if RENDER_URL.startswith("http"):
                with urllib.request.urlopen(RENDER_URL, timeout=15) as res:
                    _ = res.read()
        except Exception:
            pass
        time.sleep(240)


def run_server():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, use_reloader=False)


def get_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=1)
    if WEBAPP_URL.startswith("https://"):
        markup.add(
            types.InlineKeyboardButton(
                text="🛠 Xizmatlarni ochish",
                web_app=types.WebAppInfo(url=WEBAPP_URL)
            )
        )
    return markup


@bot.message_handler(commands=["start"])
def start_message(message):
    text = (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "Barcha uy-joy remont xizmatlari\n\n"
        "📞 Bog'lanish uchun telefon: <code>+998939703088</code>\n"
        "💬 Telegram: @Ustalar_2026_bot"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=get_keyboard()
    )


@bot.message_handler(func=lambda m: True)
def any_message(message):
    text = (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "📞 Bog'lanish uchun telefon: <code>+998939703088</code>\n"
        "💬 Telegram: @Ustalar_2026_bot"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=get_keyboard()
    )


if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    threading.Thread(target=keep_alive, daemon=True).start()
    bot.remove_webhook()
    time.sleep(2)
    while True:
        try:
            bot.infinity_polling(
                skip_pending=True,
                timeout=30,
                long_polling_timeout=25
            )
        except Exception as e:
            print("Polling qayta ulanmoqda:", e)
            time.sleep(5)
            
