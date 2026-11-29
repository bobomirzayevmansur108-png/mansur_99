import os
import json
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
import telebot
from telebot import types

TOKEN = "9162722553:AAHq-a0hbHHhxjsUp5YlDXYgOUS8Ctj13cQ"
ADMIN_ID = 7411795364

APP_URL = os.environ.get("RENDER_EXTERNAL_URL", "https://mansur-99.onrender.com")

bot = telebot.TeleBot(TOKEN)

def run_web_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler)
    server.serve_forever()

threading.Thread(target=run_web_server, daemon=True).start()

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    web_app = types.WebAppInfo(url=APP_URL)
    markup.add(types.KeyboardButton("📱 Ilovani ochish (Usta Mansur)", web_app=web_app))
    markup.add("⚡ Elektromontaj", "🚰 Santexnika")
    markup.add("🧱 Kafel va plitka", "🎨 Kraska va oboy")
    markup.add("📞 Bog'lanish")

    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! 👋\n"
        "<b>Usta Mansur</b> — uyga usta chaqirish xizmatiga xush kelibsiz!\n\n"
        "👇 Chiroyli menyu va narxlarni ko‘rish uchun pastdagi <b>«📱 Ilovani ochish»</b> tugmasini bosing:",
        parse_mode="HTML",
        reply_markup=markup
    )

@bot.message_handler(content_types=['web_app_data'])
def handle_webapp_data(message):
    try:
        data = json.loads(message.web_app_data.data)
        service = data.get("service", "Ko'rsatilmagan")
        phone = data.get("phone", "Ko'rsatilmagan")
        address = data.get("address", "Ko'rsatilmagan")
        user = message.from_user
        username = f"@{user.username}" if user.username else user.first_name

        admin_text = (
            "🆕 <b>YANGI BUYURTMA (Mini App)</b>\n\n"
            f"🛠 <b>Xizmat:</b> {service}\n"
            f"👤 <b>Mijoz:</b> {username}\n"
            f"📱 <b>Telefon:</b> {phone}\n"
            f"📍 <b>Manzil / Izoh:</b> {address}\n"
            f"🆔 <b>Chat ID:</b> <code>{message.chat.id}</code>"
        )
        bot.send_message(ADMIN_ID, admin_text, parse_mode="HTML")
        bot.send_message(
            message.chat.id,
            "✅ <b>Buyurtmangiz qabul qilindi!</b>\nUsta Mansur tez orada siz bilan bog‘lanadi.",
            parse_mode="HTML"
        )
    except Exception as e:
        bot.send_message(ADMIN_ID, f"Xatolik: {e}")

@bot.message_handler(func=lambda m: True)
def fallback(message):
    if message.text == "📞 Bog'lanish":
        bot.send_message(message.chat.id, "📞 Usta Mansur: +998 93 970 30 88")
    else:
        bot.send_message(
            message.chat.id,
            "Buyurtma berish uchun pastdagi <b>«📱 Ilovani ochish»</b> tugmasini bosing yoki /start yuboring.",
            parse_mode="HTML"
        )

print("Usta Mansur Mini App boti ishga tushdi...")
bot.infinity_polling()

