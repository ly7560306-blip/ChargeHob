import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
ADMIN = "https://t.me/ChargeHob"

def main_kb():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("🎵 شحن تيك توك", callback_data="tiktok"))
    kb.add(InlineKeyboardButton("📺 شحن بيغو", callback_data="bigo"))
    kb.add(InlineKeyboardButton("🎮 شحن ببجي", callback_data="pubg"))
    kb.add(InlineKeyboardButton("🔥 شحن فري فاير", callback_data="freefire"))
    kb.add(InlineKeyboardButton("📞 تواصل معنا", url=ADMIN))
    return kb

def back_kb():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("📩 اطلب هلق", url=ADMIN))
    kb.add(InlineKeyboardButton("🔙 رجوع", callback_data="back"))
    return kb

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "👋 أهلا فيك بـ ChargeHob\nاختر الخدمة:", reply_markup=main_kb())

@bot.callback_query_handler(func=lambda call: True)
def all_buttons(call):
    bot.answer_callback_query(call.id)
    if call.data == "back":
        bot.edit_message_text("👋 أهلا فيك بـ ChargeHob\nاختر الخدمة:", call.message.chat.id, call.message.message_id, reply_markup=main_kb())
    elif call.data == "tiktok":
        bot.edit_message_text("🎵 شحن تيك توك\n\n100 كوينز = 1.5$\n500 كوينز = 6$\n1000 كوينز = 11$", call.message.chat.id, call.message.message_id, reply_markup=back_kb())
    elif call.data == "bigo":
        bot.edit_message_text("📺 شحن بيغو\nتواصل معنا للأسعار 👇", call.message.chat.id, call.message.message_id, reply_markup=back_kb())
    elif call.data == "pubg":
        bot.edit_message_text("🎮 شحن ببجي\nتواصل معنا للأسعار 👇", call.message.chat.id, call.message.message_id, reply_markup=back_kb())
    elif call.data == "freefire":
        bot.edit_message_text("🔥 شحن فري فاير\nتواصل معنا للأسعار 👇", call.message.chat.id, call.message.message_id, reply_markup=back_kb())

bot.infinity_polling()
