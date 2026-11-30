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
        [InlineKeyboardButton("💳 طرق الدفع", callback_data="pay")],
        [InlineKeyboardButton("📩 تواصل معنا", url="https://t.me/AliSy_Charge")],
    ]
    await update.message.reply_text("أهلاً فيك بـ ChargeHob ✨\n\nاختر الخدمة:", reply_markup=InlineKeyboardMarkup(keyboard))

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "tiktok":
        text = "🎵 شحن تيك توك 🎵\n\n100 كوينز = $1.5\n500 كوينز = $6\n1000 كوينز = $11\n\nللطلب تواصل معنا 👇"
    elif query.data == "bigo":
        text = "🎤 شحن بيغو 🎤\n\n100 كوينز = $2\n500 كوينز = $9\n1000 كوينز = $17"
    elif query.data == "likee":
        text = "💜 شحن لايكي 💜\n\n100 كوينز = $1.5\n500 كوينز = $6.5\n1000 كوينز = $12"
    elif query.data == "shahid":
        text = "🎬 شحن شاهد 🎬\n\nشهر VIP = $4\n3 شهور = $10"
    elif query.data == "pay":
        text = "💳 طرق الدفع:\n\n✅ Wish Money\n✅ OMT\n✅ Western Union\n✅ USDT - TRC20\n✅ تحويل بنكي\n\nابعت الوصل على @AliSy_Charge"
    elif query.data == "back":
        await start(update, context)
        return
    else:
        return
    kb = [[InlineKeyboardButton("📩 اطلب هلق", url="https://t.me/AliSy_Charge")],
          [InlineKeyboardButton("🔙 رجوع", callback_data="back")]]
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.run_polling()
