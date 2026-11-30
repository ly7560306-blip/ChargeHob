import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎵 شحن تيك توك", callback_data="tiktok")],
        [InlineKeyboardButton("🎤 شحن بيغو", callback_data="bigo")],
        [InlineKeyboardButton("💜 شحن لايكي", callback_data="likee")],
        [InlineKeyboardButton("🎬 شحن شاهد", callback_data="shahid")],
        [InlineKeyboardButton("💳 طرق الدفع", callback_data="payment")],
        [InlineKeyboardButton("📩 تواصل معنا", url="https://t.me/ly75603")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "أهلا فيك بـ ChargeHub ✨\nاختر الخدمة يلي بدك ياها:"
    if update.callback_query:
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup)
        return
    await update.message.reply_text(text, reply_markup=reply_markup)

