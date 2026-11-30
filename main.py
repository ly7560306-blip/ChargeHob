import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

9226592991:AAHEckgF0aeTOFt8wcfGjL3GPb2_aVA_6hAAAFXEwLtTrggbR5fAMSEXA3xfDF21GTwqEc"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🚀 ابدأ الآن", callback_data="start")],
        [InlineKeyboardButton("🎵 شحن تيك توك", callback_data="tiktok")],
        [InlineKeyboardButton("🎤 شحن بيغو", callback_data="bigo")],
        [InlineKeyboardButton("💜 شحن لايكي", callback_data="likee")],
        [InlineKeyboardButton("🎬 شحن شاهد", callback_data="shahid")],
        [InlineKeyboardButton("📞 تواصل معنا", callback_data="contact")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("أهلا فيك بـ ChargeHob ⚡\nشو بدك تشحن اليوم؟", reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "tiktok":
        await query.edit_message_text("شحن تيك توك 🎵:\n100 كوينز = 1.5$\n500 كوينز = 6$\n1000 كوينز = 11$\n\nللطلب تواصل معنا @ChargeHob")
    elif query.data == "bigo":
        await query.edit_message_text("شحن بيغو 🎤:\n100 كوينز = 2$\n500 كوينز = 9$\n1000 كوينز = 17$\n\nللطلب تواصل معنا @ChargeHob")
    elif query.data == "likee":
        await query.edit_message_text("شحن لايكي 💜:\n100 كوينز = 1.5$\n500 كوينز = 6.5$\n1000 كوينز = 12$\n\nللطلب تواصل معنا @ChargeHob")
    elif query.data == "shahid":
        await query.edit_message_text("شحن شاهد 🎬:\nشهر شاهد VIP = 4$\n3 شهور = 10$\n\nللطلب تواصل معنا @ChargeHob")
    elif query.data == "contact":
        await query.edit_message_text("تواصل معنا:\n@AliSy_Charge\n\n💳 طرق الدفع:\n✅ Wish Money\n✅ OMT\n✅ Western Union\n✅ USDT - TRC20\n✅ تحويل بنكي")
async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot is running...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
