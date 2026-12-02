import os
import threading
import time
import urllib.request
from flask import Flask
import telebot
from telebot import types

BOT_TOKEN = "9162722553:AAF3o9shLj0mKzEpqhU1qy2PVJ2e8NZrINo".strip()
RENDER_URL = "https://sizning-bot.onrender.com".strip()
WEBAPP_URL = "https://bobomirzayevmansur108-png.github.io/mansur_99/".strip()

bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)


@app.route("/")
def home():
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


def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, use_reloader=False)


def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton(
            text="🛠 Xizmatlarni ochish",
            web_app=types.WebAppInfo(url=WEBAPP_URL)
        )
    )
    return markup


def info_text():
    return (
        "<b>Mansur usta — Qaraqalpogʻiston (Qongʻirot tumani)</b>\n"
        "Barcha uy-joy remont xizmatlari\n\n"
        "📞 Bog'lanish uchun telefon: <code>+998939703088</code>\n"
        "💬 Telegram: @Ustalar_2026_bot"
    )


@bot.message_handler(commands=["start"])
def cmd_start(message):
    bot.send_message(
        message.chat.id,
        info_text(),
        parse_mode="HTML",
        reply_markup=main_menu()
    )


@bot.message_handler(func=lambda m: True)
def cmd_all(message):
    bot.send_message(
        message.chat.id,
        info_text(),
        parse_mode="HTML",
        reply_markup=main_menu()
    )


if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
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
        except Exception as err:
            print("Polling qayta ulanmoqda:", err)
            time.sleep(5)
            
