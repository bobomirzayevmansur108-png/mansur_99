import os
import telebot
from telebot import types

BOT_TOKEN = os.getenv("BOT_TOKEN", "9162722553:AAHq-a0hbHHhxjsUp5YlDXYgOUS8Ctj13cQ")
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://bobomirzayevmansur108-png.github.io/mansur_99/")

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    markup = types.InlineKeyboardMarkup()
    web_app_btn = types.InlineKeyboardButton(
        text="🛠 Xizmatlar va Ustalar (Menyu)",
        web_app=types.WebAppInfo(url=WEB_APP_URL)
    )
    contact_btn = types.InlineKeyboardButton(
        text="📞 Usta bilan bog'lanish (+998939703088)",
        url="https://t.me/usta_mansur_uz"
    )
    markup.add(web_app_btn)
    markup.add(contact_btn)

    text = (
        "🏠 <b>Usta Mansur — Qoraqalpog‘iston</b>\n"
        "Barcha remont va qurilish xizmatlari.\n\n"
        "✅ Karta yoki shaxsiy ma’lumot kiritish shart emas.\n"
        "💬 Narxlar usta bilan kelishiladi.\n"
        "📞 Raqam: <b>+998939703088</b>\n"
        "✈️ Telegram: <b>@usta_mansur_uz</b>\n\n"
        "Quyidagi tugmani bosib xizmatlarni ko‘ring:"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=markup)


if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling(skip_pending=True)
    
