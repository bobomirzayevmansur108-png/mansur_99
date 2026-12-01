import os
import time
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot
from telebot import types

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9162722553:AAG7ykeixHrM9fzhq4ZFsvVOpp19Two_bMo")
WEB_APP_URL = "https://bobomirzayevmansur108-png.github.io/mansur_99/"
PHONE_NUMBER = "+998939703088"
TG_LINK = "https://t.me/mansur300888"

bot = telebot.TeleBot(BOT_TOKEN)


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write("Bot is running".encode("utf-8"))

    def log_message(self, format, *args):
        return


def run_web_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


@bot.message_handler(commands=["start"])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    web_app_btn = types.KeyboardButton(
        text="📱 Ilovani ochish (Usta Mansur)",
        web_app=types.WebAppInfo(url=WEB_APP_URL),
    )
    markup.add(web_app_btn)
    markup.add(
        types.KeyboardButton("⚡ Elektrik"),
        types.KeyboardButton("🚿 Santexnik"),
    )
    markup.add(
        types.KeyboardButton("🧱 Kafelchi"),
        types.KeyboardButton("🎨 Bo'yoqchi"),
    )
    markup.add(
        types.KeyboardButton("🏠 Tom / Gipsokarton"),
        types.KeyboardButton("🪵 Pol / Eshik / Plotnik"),
    )
    markup.add(
        types.KeyboardButton("🏗️ Fundament"),
        types.KeyboardButton("🔥 Svarchik"),
    )
    markup.add(
        types.KeyboardButton("🚪 Eshik/oyna"),
        types.KeyboardButton("🛠️ Barcha xizmatlar"),
    )
    markup.add(types.KeyboardButton("📞 Bog'lanish"))

    text = (
        "Assalomu alaykum! 👋\n"
        "<b>Mansur usta — Qaraqalpog'iston (Qong'irot)</b>\n"
        "Uy-joy remont xizmatlariga xush kelibsiz!\n\n"
        "Kerakli xizmatni tanlang yoki pastdagi <b>«📱 Ilovani ochish»</b> tugmasini bosing. "
        "Narx ish hajmiga qarab usta bilan kelishiladi."
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=markup)


@bot.message_handler(func=lambda m: True)
def handle_text(message):
    inline = types.InlineKeyboardMarkup()
    inline.add(types.InlineKeyboardButton("💬 Telegramda yozish", url=TG_LINK))

    info = (
        f"<b>{message.text}</b>\n\n"
        f"Usta: <b>Mansur usta</b> (Qaraqalpog'iston / Qong'irot)\n"
        f"Telefon: <b>{PHONE_NUMBER}</b>\n"
        f"Narx ish hajmiga qarab usta bilan kelishiladi."
    )
    bot.send_message(message.chat.id, info, parse_mode="HTML", reply_markup=inline)


def start_polling_loop():
    while True:
        try:
            bot.infinity_polling(
                skip_pending=True,
                interval=1,
                timeout=20,
                long_polling_timeout=20,
            )
        except Exception as e:
            err_str = str(e)
            if "409" in err_str:
                time.sleep(5)
            else:
                time.sleep(3)


if __name__ == "__main__":
    threading.Thread(target=run_web_server, daemon=True).start()
    start_polling_loop()
    
