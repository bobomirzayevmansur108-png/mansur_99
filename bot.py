import telebot
from telebot import types

BOT_TOKEN = "9162722553:AAHq-a0hbHHhxjsUp5YlDXYgOUS8Ctj13cQ"
ADMIN_ID = 7411795364

bot = telebot.TeleBot(BOT_TOKEN)
user_orders = {}

SERVICES = [
    "⚡ Elektromontaj",
    "🚿 Santexnika",
    "🧱 Kafel va plitka",
    "🎨 Kraska va oboy",
    "🪚 Mebel va eshik",
    "🔧 Boshqa remont ishlari",
]


def main_menu():
  markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
  buttons = [types.KeyboardButton(s) for s in SERVICES]
  markup.add(*buttons)
  markup.add(types.KeyboardButton("📞 Bog‘lanish"))
  return markup


@bot.message_handler(commands=["start"])
def start_cmd(message):
  chat_id = message.chat.id
  user_orders.pop(chat_id, None)
  text = (
      "Assalomu alaykum! 👋\n"
      "**Barcha remont xizmatlari — Usta Mansur** botiga xush kelibsiz.\n\n"
      "Kerakli xizmat turini tanlang:"
  )
  bot.send_message(chat_id, text, reply_markup=main_menu(), parse_mode="Markdown")


@bot.message_handler(func=lambda m: m.text == "📞 Bog‘lanish")
def contact_info(message):
  text = (
      "📞 **Usta Mansur bilan bog‘lanish:**\n"
      "Xizmat turini tanlab, buyurtma qoldirishingiz mumkin — siz bilan tez"
      " orada bog‘lanamiz."
  )
  bot.send_message(message.chat.id, text, reply_markup=main_menu(), parse_mode="Markdown")


@bot.message_handler(func=lambda m: m.text in SERVICES)
def choose_service(message):
  chat_id = message.chat.id
  user_orders[chat_id] = {"service": message.text, "step": "phone"}

  markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
  markup.add(types.KeyboardButton("📱 Telefon raqamni yuborish", request_contact=True))
  markup.add(types.KeyboardButton("⬅️ Bekor qilish"))

  bot.send_message(
      chat_id,
      f"Tanlangan xizmat: *{message.text}*\n\n"
      "Iltimos, telefon raqamingizni yuboring (tugmani bosing yoki raqamni"
      " yozing):",
      reply_markup=markup,
      parse_mode="Markdown",
  )


@bot.message_handler(func=lambda m: m.text == "⬅️ Bekor qilish")
def cancel_order(message):
  chat_id = message.chat.id
  user_orders.pop(chat_id, None)
  bot.send_message(chat_id, "Buyurtma bekor qilindi.", reply_markup=main_menu())


@bot.message_handler(content_types=["contact"])
def handle_contact(message):
  chat_id = message.chat.id
  if chat_id not in user_orders or user_orders[chat_id].get("step") != "phone":
    return

  phone = message.contact.phone_number
  user_orders[chat_id]["phone"] = phone
  user_orders[chat_id]["step"] = "address"

  markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
  markup.add(types.KeyboardButton("⬅️ Bekor qilish"))

  bot.send_message(
      chat_id,
      "Endi manzilni va qisqacha izohni yozib yuboring (masalan: *Chilonzor"
      " 5-kvartal, 12-uy, kranni almashtirish kerak*):",
      reply_markup=markup,
      parse_mode="Markdown",
  )


@bot.message_handler(func=lambda m: True)
def handle_text(message):
  chat_id = message.chat.id
  if chat_id not in user_orders:
    bot.send_message(
        chat_id,
        "Buyurtma berish uchun menyudan xizmatni tanlang yoki /start bosing.",
        reply_markup=main_menu(),
    )
    return

  state = user_orders[chat_id]

  if state.get("step") == "phone":
    state["phone"] = message.text.strip()
    state["step"] = "address"
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add(types.KeyboardButton("⬅️ Bekor qilish"))
    bot.send_message(
        chat_id,
        "Endi manzilni va qisqacha izohni yozib yuboring:",
        reply_markup=markup,
    )
    return

  if state.get("step") == "address":
    address = message.text.strip()
    service = state["service"]
    phone = state["phone"]
    client_name = message.from_user.first_name or "Mijoz"
    username = f"@{message.from_user.username}" if message.from_user.username else "Yo‘q"

    admin_text = (
        "🆕 **YANGI BUYURTMA (Usta Mansur)**\n\n"
        f"🛠 **Xizmat:** {service}\n"
        f"👤 **Mijoz:** {client_name} ({username})\n"
        f"📱 **Telefon:** `{phone}`\n"
        f"📍 **Manzil / Izoh:** {address}\n"
        f"🆔 **Chat ID:** `{chat_id}`"
    )

    try:
      bot.send_message(ADMIN_ID, admin_text, parse_mode="Markdown")
    except Exception as e:
      print("Adminga yuborishda xato:", e)

    user_orders.pop(chat_id, None)
    bot.send_message(
        chat_id,
        "✅ **Buyurtmangiz qabul qilindi!**\n"
        "Usta Mansur tez orada siz bilan bog‘lanadi.",
        reply_markup=main_menu(),
        parse_mode="Markdown",
    )


print("Usta Mansur boti ishga tushdi...")
bot.infinity_polling(skip_pending=True)
