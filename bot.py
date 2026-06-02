import asyncio
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8621378889:AAFX23EKqXUjss5tm1TmCMGzMJqK-CymjMc"

AWAY_MESSAGE = "سلام! الان در دسترس نیستم، اما به محض آزادی حتما پاسخ میدم. 🙏"

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.from_user.is_bot:
        return
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    await asyncio.sleep(1.5)
    await update.message.reply_text(AWAY_MESSAGE)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
    print("ربات در حال اجراست...")
    app.run_polling()

if __name__ == '__main__':
    main()