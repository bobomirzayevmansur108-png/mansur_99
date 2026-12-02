import os
import threading
from flask import Flask
import telebot
from telebot import types

TOKEN = (
    os.environ.get("BOT_TOKEN")
    or os.environ.get("TOKEN")
    or "9162722553:AAGgGe3BTQp1tqaH1QGaz4saVBC3MpvI8-I"
).strip()

WEB_APP_URL = "https://bobomirzayevmansur108-png.github.io/mansur_99/"

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

WELCOME_TEXT = (
    "Mansur usta — Qaraqalpogʻiston (Qoʻngʻirot tumani)\n"
    "Barcha uy-joy remont xizmatlari\n\n"
    "📞 Bogʻlanish uchun telefon:\n"
    "+998939703088\n"
    "💬 Telegram: @Ustalar_2026_bot"
)


def make_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(
        text="🛠 Xizmatlarni ochish",
        web_app=types.WebAppInfo(url=WEB_APP_URL),
    )
    markup.add(btn)
    return markup


@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.send_message(
        message.chat.id,
        WELCOME_TEXT,
        reply_markup=make_keyboard(),
    )


@bot.message_handler(func=lambda m: True)
def handle_any_message(message):
    bot.send_message(
        message.chat.id,
        WELCOME_TEXT,
        reply_markup=make_keyboard(),
    )


@app.route("/", methods=["GET", "HEAD"])
def home():
    return "OK", 200


def run_bot():
    try:
        bot.remove_webhook()
    except Exception:
        pass
    try:
        bot.set_chat_menu_button(
            menu_button=types.MenuButtonWebApp(
                text="Xizmatlar",
                web_app=types.WebAppInfo(url=WEB_APP_URL),
            )
        )
    except Exception:
        pass
    bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=25)


threading.Thread(target=run_bot, daemon=True).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
    
