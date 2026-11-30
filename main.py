import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

PRICES = {
    "tiktok": "🎵 شحن تيك توك\n\n100 عملة - 1.5$\n500 عملة - 6$\n1000 عملة - 11$",
    "bigo": "🎤 شحن بيغو\n\n1000 بيغو - 8$\n5000 بيغو - 35$",
    "pubg": "🎮 شحن ببجي\n\n60 شدة - 1$\n325 شدة - 5$\n660 شدة - 10$",
    "freefire": "🔥 شحن فري فاير\n\n100 جوهرة - 1$\n310 جوهرة - 3$\n520 جوهرة - 5$",
}

def main_menu():
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("🎵 شحن تيك توك", callback_data="show_tiktok"),
        InlineKeyboardButton("🎤 شحن بيغو", callback_data="show_bigo"),
        InlineKeyboardButton("🎮 شحن ببجي", callback_data="show_pubg"),
        InlineKeyboardButton("🔥 شحن فري فاير", callback_data="show_freefire"),
        InlineKeyboardButton("📞 تواصل معنا", callback_data="contact"),
    )
    return kb

def back_menu(service):
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("🛒 اطلب هلق", callback_data=f"order_{service}"),
        InlineKeyboardButton("🔙 رجوع", callback_data="back"),
    )
    return kb

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "أهلا فيك بـ ChargeHob ✨\nاختر الخدمة:", reply_markup=main_menu())

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    try:
        bot.answer_callback_query(call.id)
    except:
        pass
    data = call.data
    chat_id = call.message.chat.id
    msg_id = call.message.message_id
    if data == "back":
        try:
            bot.delete_message(chat_id, msg_id)
        except:
            pass
        bot.send_message(chat_id, "أهلا فيك بـ ChargeHob ✨\nاختر الخدمة:", reply_markup=main_menu())
        return
    if data.startswith("show_"):
        service = data.replace("show_", "")
        if service in PRICES:
            try:
                bot.delete_message(chat_id, msg_id)
            except:
                pass
            bot.send_message(chat_id, PRICES[service], reply_markup=back_menu(service))
        return
    if data.startswith("order_"):
        service = data.replace("order_", "")
        try:
            bot.delete_message(chat_id, msg_id)
        except:
            pass
        kb = InlineKeyboardMarkup()
        kb.add(InlineKeyboardButton("🔙 رجوع", callback_data="back"))
        bot.send_message(chat_id, f"تمام! ✅\nلطلب {service} ابعت اسم حسابك و الكمية.", reply_markup=kb)
        return
    if data == "contact":
        try:
            bot.delete_message(chat_id, msg_id)
        except:
            pass
        kb = InlineKeyboardMarkup()
        kb.add(InlineKeyboardButton("🔙 رجوع", callback_data="back"))
        bot.send_message(chat_id, "📞 تواصل معنا: @ChargeHob", reply_markup=kb)
        return

print("Bot is running...")
bot.infinity_polling()
