import os, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ.get("BOT_TOKEN")

PROGRAMS = ReplyKeyboardMarkup([
    ["🎵 TikTok", "📺 Bigo Live"],
    ["👍 Likee", "🎬 Shahid شاهد"],
    ["🤑 شحن الرصيد"],
    ["👤 حسابي", "🔔 الدعم والتواصل"],
], resize_keyboard=True)

PAYMENT = ReplyKeyboardMarkup([
    ["💲 USDT", "💸 Wish Money"],
    ["🔙 رجوع"]
], resize_keyboard=True)

BACK = ReplyKeyboardMarkup([["🔙 رجوع"]], resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً فيك بـ ChargeHub ✨\n\nاختر البرنامج يلي بدك تشحنلو 👇", reply_markup=PROGRAMS)

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "🔙 رجوع":
        await update.message.reply_text("اختر البرنامج 👇", reply_markup=PROGRAMS)
    elif text == "🤑 شحن الرصيد":
        await update.message.reply_text("اختر طريقة الدفع 👇", reply_markup=PAYMENT)
    elif text in ["🎵 TikTok", "📺 Bigo Live", "👍 Likee", "🎬 Shahid شاهد"]:
        context.user_data["program"] = text
        await update.message.reply_text(f"اخترت {text} ✅\n\nهلق اختر طريقة الدفع 👇", reply_markup=PAYMENT)
    elif text in ["💲 USDT", "💸 Wish Money"]:
        prog = context.user_data.get("program", "شحن الرصيد")
        await update.message.reply_text(f"تمام ✅\n\nالبرنامج: {prog}\nطريقة الدفع: {text}\n\nابعت الكمية يلي بدك تشحنها.", reply_markup=PAYMENT)
    elif text == "👤 حسابي":
        await update.message.reply_text("حسابك:\nالرصيد: 0\nتحويلاتك: لا يوجد", reply_markup=BACK)
    elif text == "🔔 الدعم والتواصل":
        await update.message.reply_text("للدعم تواصل معنا: @username", reply_markup=BACK)

def run_server():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
        def log_message(self, *a): pass
    HTTPServer(("0.0.0.0", port), H).serve_forever()

if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    app.run_polling()
