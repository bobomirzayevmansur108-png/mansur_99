import threading
import time
import urllib.request
from flask import Flask
import telebot
from telebot import types

BOT_TOKEN = "9162722553:AAF3o9shLj0mKzEpqhU1qy2PVJ2e8NZrINo"

# Render manzilingizni o'zingiznikiga yozing (oxirida / bo'lmasin):
RENDER_URL = "https://sizning-bot.onrender.com"

# GitHub Pages Web App manzilingizni o'zingiznikiga yozing:
WEBAPP_URL = "https://sizning-github.github.io/"

bot = telebot.TeleBot(BOT_TOKEN.strip())
flask_app = Flask(__name__)


@flask_app.route("/")
def index_route():
    return "OK"


def _ping_loop():
    time.sleep(15)
    while True:
        try:
            if RENDER_URL.startswith("http"):
                with urllib.request.urlopen(RENDER_URL, timeout=15) as r:
                    _ = r.read()
        except Exception:
            pass
        time.sleep(240)


def start_server_and_ping():
    port = int(__import__("os").environ.get("PORT", 10000))
    threading.Thread(target=_ping_loop, daemon=True).start()
    threading.Thread(
        target=lambda: flask_app.run(host="0.0.0.0", port=port, use_reloader=False),
        daemon=True
    ).start()


def main_keyboard():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(
        types.InlineKeyboardButton(
            text="🛠 Xizmatlarni ochish",
            web_app=types.WebAppInfo(url=WEBAPP_URL)
        ),
        types.InlineKeyboardButton(
            text="📞 Ustaga bog'lanish (+998939703088)",
            url="tel:+998939703088"
        )
    )
    return kb


@bot.message_handler(commands=["start"])
def on_start(message):
    text = (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "Barcha uy-joy remont xizmatlari\n\n"
        "📞 Telefon: <code>+998939703088</code>\n"
        "💬 Telegram: @Ustalar_2026_bot"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=main_keyboard())


@bot.message_handler(func=lambda m: True)
def on_text(message):
    text = (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "📞 Bog'lanish: <code>+998939703088</code>\n"
        "💬 Telegram: @Ustalar_2026_bot"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=main_keyboard())


if __name__ == "__main__":
    start_server_and_ping()
    while True:
        try:
            bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=25)
        except Exception:
            time.sleep(5)
            
