import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = "9162722553:AAHq-a0hbHHhxjsUp5YlDXYgOUS8Ctj13cQ"
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://bobomirzayevmansur108-png.github.io/mansur_99/")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛠 Xizmatlar va Ustalar (Menyu)", web_app=WebAppInfo(url=WEB_APP_URL))],
        [InlineKeyboardButton("📞 Usta bilan bog'lanish (+998939703088)", url="https://t.me/usta_mansur_uz")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        "🏠 <b>Usta Mansur — Qoraqalpog‘iston</b>\n"
        "Barcha remont va qurilish xizmatlari.\n\n"
        "✅ Karta yoki shaxsiy ma’lumot kiritish shart emas.\n"
        "💬 Narxlar usta bilan kelishiladi.\n"
        "📞 Raqam: <b>+998939703088</b>\n"
        "✈️ Telegram: <b>@usta_mansur_uz</b>\n\n"
        "Quyidagi tugmani bosib xizmatlarni ko‘ring:"
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=reply_markup)


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
    
