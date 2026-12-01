import os
import threading
import time
import urllib.request
from flask import Flask
import telebot
from telebot import types

BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
# Render manzilingizni o'zingiznikiga almashtiring (oxirida / bo'lmasin):
RENDER_URL = os.environ.get("RENDER_URL", "https://ustalar-2026-bot.onrender.com").strip()
# GitHub Pages Web App manzilingizni o'zingiznikiga almashtiring:
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://username.github.io/index.html").strip()

bot = telebot.TeleBot(BOT_TOKEN)
flask_app = Flask(__name__)


@flask_app.route("/")
def index_route():
    return "OK - Bot uyg'oq"


def _ping_worker():
    """Hech kim yozmasa ham bot uxlamasligi uchun har 4 daqiqada manzilga so'rov yuboradi."""
    time.sleep(15)
    while True:
        try:
            if RENDER_URL.startswith("http"):
                req = urllib.request.Request(
                    RENDER_URL,
                    headers={"User-Agent": "KeepAliveBot/1.0"}
                )
                with urllib.request.urlopen(req, timeout=15) as resp:
                    _ = resp.read()
        except Exception as err:
            print("Keep-alive ping:", err)
        time.sleep(240)


def start_always_awake():
    port = int(os.environ.get("PORT", 10000))
    threading.Thread(target=_ping_worker, daemon=True).start()
    threading.Thread(
        target=lambda: flask_app.run(host="0.0.0.0", port=port, use_reloader=False),
        daemon=True
    ).start()


def build_main_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=1)
    webapp_btn = types.InlineKeyboardButton(
        text="🛠 Xizmatlar menyusini ochish",
        web_app=types.WebAppInfo(url=WEBAPP_URL)
    )
    call_btn = types.InlineKeyboardButton(
        text="📞 Ustaga bog'lanish (+998939703088)",
        url="tel:+998939703088"
    )
    markup.add(webapp_btn, call_btn)
    return markup


@bot.message_handler(commands=["start"])
def handle_start(message):
    text = (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "Barcha uy-joy remont xizmatlari\n\n"
        "📞 Telefon: <code>+998939703088</code>\n"
        "💬 Bot: @Ustalar_2026_bot\n\n"
        "Kerakli bo'limni tanlang va usta bilan bevosita bog'laning."
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=build_main_keyboard()
    )


@bot.message_handler(func=lambda m: True)
def handle_any_message(message):
    text = (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "📞 Bog'lanish uchun: <code>+998939703088</code>\n"
        "💬 Telegram: @Ustalar_2026_bot"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=build_main_keyboard()
    )


if __name__ == "__main__":
    start_always_awake()
    while True:
        try:
            bot.infinity_polling(
                skip_pending=True,
                timeout=30,
                long_polling_timeout=25
            )
        except Exception as err:
            print("Polling qayta ulanmoqda:", err)
            time.sleep(5)
            
