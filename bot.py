import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

TOKEN = "7824708147:AAF5Bj2-VHbkR6N8S9JgyuyuGDaYF1Hddog"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# When starting the bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Ciao Davide, sono la tua segretaria digitale!\n\n"
        "Scrivimi un task (es: 'Chiamare Unipol domani alle 10') e lo salvo. "
        "Riceverai i riepiloghi e i reminder automatici."
    )

# When sending a task
async def save_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task = update.message.text
    keyboard = [
        [InlineKeyboardButton("✅ Fatto", callback_data="done"),
         InlineKeyboardButton("⏰ Rimanda 1h", callback_data="delay1h"),
         InlineKeyboardButton("➡️ Domani", callback_data="tomorrow")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        f"📌 Ho registrato il task:\n\n{task}\n\nVuoi gestirlo subito?",
        reply_markup=reply_markup
    )

# When pressing buttons
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    choice = query.data
    if choice == "done":
        text = "✅ Segnato come fatto!"
    elif choice == "delay1h":
        text = "⏰ Rimandato di 1 ora!"
    elif choice == "tomorrow":
        text = "➡️ Spostato a domani!"
    else:
        text = "Operazione aggiornata."
    await query.edit_message_text(text=text)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, save_task))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
