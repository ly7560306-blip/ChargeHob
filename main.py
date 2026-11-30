import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes, ConversationHandler

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

SERVICES = {
    "tiktok": {"name": "🎵 شحن تيك توك", "packages": ["100 كوينز - 1.5$", "500 كوينز - 6$", "1000 كوينز - 11$", "5000 كوينز - 50$"]},
    "pubg": {"name": "🔫 شحن ببجي", "packages": ["60 شدة - 1$", "325 شدة - 5$", "660 شدة - 10$", "1800 شدة - 25$"]},
    "freefire": {"name": "🔥 شحن فري فاير", "packages": ["100 جوهرة - 1$", "310 جوهرة - 3$", "520 جوهرة - 5$", "1060 جوهرة - 10$"]},
    "bigo": {"name": "🎤 شحن بيغو", "packages": ["100 بيغو - 1.5$", "500 بيغو - 7$", "1000 بيغو - 13$"]},
    "likee": {"name": "💜 شحن لايكي", "packages": ["100 جوهرة - 1.5$", "500 جوهرة - 6$", "1000 جوهرة - 11$"]},
    "shahid": {"name": "🎬 شحن شاهد", "packages": ["اشتراك شهر - 5$", "اشتراك 3 شهور - 12$", "اشتراك سنة - 40$"]},
}

CHOOSING_SERVICE, CHOOSING_PACKAGE, ASK_ID, ASK_PAYMENT = range(4)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []
    for key, s in SERVICES.items():
        keyboard.append([InlineKeyboardButton(s["name"], callback_data=f"service_{key}")])
    keyboard.append([InlineKeyboardButton("💳 طرق الدفع", callback_data="payment")])
    keyboard.append([InlineKeyboardButton("📩 تواصل معنا", url="https://t.me/AliSy_Charge")])
    await update.message.reply_text("✨ أهلاً فيك بـ ChargeHob\n\nاختر الخدمة:", reply_markup=InlineKeyboardMarkup(keyboard))

async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🆔 الـ ID تبعك هو:\n`{update.message.from_user.id}`\n\nانسخو وحطو في Railway باسم ADMIN_ID", parse_mode="Markdown")

async def choose_service(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "payment":
        await query.edit_message_text("💳 طرق الدفع:\n\n- Whish Money\n- OMT\n- USDT\n\nللاستفسار: @AliSy_Charge", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع", callback_data="back")]]))
        return CHOOSING_PACKAGE
    service_key = query.data.replace("service_", "")
    context.user_data["service"] = SERVICES[service_key]["name"]
    keyboard = [[InlineKeyboardButton(p, callback_data=f"package_{p}")] for p in SERVICES[service_key]["packages"]]
    keyboard.append([InlineKeyboardButton("🔙 رجوع", callback_data="back")])
    await query.edit_message_text(f"{SERVICES[service_key]['name']}\n\nاختر الباقة:", reply_markup=InlineKeyboardMarkup(keyboard))
    return CHOOSING_PACKAGE

async def choose_package(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "back":
        keyboard = [[InlineKeyboardButton(s["name"], callback_data=f"service_{k}")] for k, s in SERVICES.items()]
        keyboard.append([InlineKeyboardButton("💳 طرق الدفع", callback_data="payment")])
        keyboard.append([InlineKeyboardButton("📩 تواصل معنا", url="https://t.me/AliSy_Charge")])
        await query.edit_message_text("✨ أهلاً فيك بـ ChargeHob\n\nاختر الخدمة:", reply_markup=InlineKeyboardMarkup(keyboard))
        return CHOOSING_SERVICE
    if query.data.startswith("package_"):
        context.user_data["package"] = query.data.replace("package_", "")
        await query.edit_message_text(f"✅ اخترت: {context.user_data['service']} - {context.user_data['package']}\n\n📝 هلق ابعت الـ ID / يوزر حسابك:")
        return ASK_ID
    return CHOOSING_PACKAGE

async def ask_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["game_id"] = update.message.text
    await update.message.reply_text("💳 هلق ابعت صورة إثبات الدفع (سكرين شوت):")
    return ASK_PAYMENT

async def ask_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    order_text = f"🛒 طلب جديد!\n\n👤 الزبون: @{user.username} ({user.first_name})\n🆔 ايدي الزبون: {user.id}\n🎮 الخدمة: {context.user_data.get('service')}\n📦 الباقة: {context.user_data.get('package')}\n🆔 ايدي اللعبة: {context.user_data.get('game_id')}"
    await update.message.reply_text("✅ تم استلام طلبك بنجاح!\n\nرح نتواصل معك بأقرب وقت.\nللاستفسار: @AliSy_Charge")
    if ADMIN_ID:
        try:
            if update.message.photo:
                await context.bot.send_photo(chat_id=int(ADMIN_ID), photo=update.message.photo[-1].file_id, caption=order_text)
            else:
                await context.bot.send_message(chat_id=int(ADMIN_ID), text=order_text + f"\n📝 ملاحظة: {update.message.text}")
        except Exception as e:
            print(f"Error: {e}")
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("تم إلغاء الطلب. اكتب /start للبدء من جديد.")
    return ConversationHandler.END

def main():
    app = Application.builder().token(TOKEN).build()
    conv = ConversationHandler(
        entry_points=[CallbackQueryHandler(choose_service, pattern="^(service_|payment)")],
        states={
            CHOOSING_PACKAGE: [CallbackQueryHandler(choose_package, pattern="^(package_|back)")],
            ASK_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_id)],
            ASK_PAYMENT: [MessageHandler(filters.PHOTO | filters.TEXT, ask_payment)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        allow_reentry=True
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", get_id))
    app.add_handler(conv)
    app.run_polling()

if __name__ == "__main__":
    main()
