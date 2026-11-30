import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

TOKEN = os.environ.get("BOT_TOKEN")

MAIN_TEXT = "👋 أهلا فيك بمتجر الشحن ⚡\n\nاختر الخدمة اللي بدك ياها 👇"

def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎵 شحن تيك توك", callback_data="service_tiktok")],
        [InlineKeyboardButton("🎤 شحن بيغو", callback_data="service_bigo")],
        [InlineKeyboardButton("💜 شحن لايكي", callback_data="service_likee")],
        [InlineKeyboardButton("🎬 شحن شاهد", callback_data="service_shahid")],
        [InlineKeyboardButton("💳 طرق الدفع", callback_data="payment")],
        [InlineKeyboardButton("📩 تواصل معنا", callback_data="contact")],
    ])

PRICES = {
    "tiktok": ("🎵 شحن تيك توك 🎵\n\n100 كوينز = 1.5$\n500 كوينز = 6$\n1000 كوينز = 11$\n5000 كوينز = 50$", "tiktok"),
    "bigo": ("🎤 شحن بيغو 🎤\n\n1000 بيغو = 10$\n5000 بيغو = 45$\n10000 بيغو = 85$", "bigo"),
    "likee": ("💜 شحن لايكي 💜\n\n1000 لايكي = 9$\n5000 لايكي = 42$\n10000 لايكي = 80$", "likee"),
    "shahid": ("🎬 شحن شاهد 🎬\n\nشهر = 4$\n3 شهور = 10$\nسنة = 30$", "shahid"),
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MAIN_TEXT, reply_markup=main_keyboard())

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    try:
        await query.message.delete()
    except:
        pass
    if data == "back_to_main":
        await query.message.reply_text(MAIN_TEXT, reply_markup=main_keyboard())
    elif data.startswith("service_"):
        name = data.replace("service_", "")
        text, key = PRICES[name]
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🛒 اطلب هلق", callback_data=f"order_{key}")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back_to_main")],
        ])
        await query.message.reply_text(text, reply_markup=kb)
    elif data.startswith("order_"):
        context.user_data["ordering"] = data.replace("order_", "")
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع", callback_data="back_to_main")]])
        await query.message.reply_text("📩 ابعت الـ ID تبعك لنكمل الطلب:", reply_markup=kb)
    elif data == "payment":
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع", callback_data="back_to_main")]])
        await query.message.reply_text("💳 طرق الدفع\n\n• Whish Money\n• OMT\n• USDT", reply_markup=kb)
    elif data == "contact":
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع", callback_data="back_to_main")]])
        await query.message.reply_text("📩 تواصل معنا: @YourUsername", reply_markup=kb)

async def handle_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if "ordering" in context.user_data:
        service = context.user_data.pop("ordering")
        await update.message.reply_text(f"✅ تم استلام طلبك لـ {service}!\nالـ ID: {update.message.text}")
    else:
        await update.message.reply_text("اكبس /start للبدء")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_id))
    app.run_polling()
