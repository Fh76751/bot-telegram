import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("8620443587:AAGr6ug7iQyUnZfLJNRgtGM_DJFxE7BgaWs")
OWNER_ID = int(os.getenv("8399844518"))

IG_LINK = "https://www.instagram.com/ryy.addhief"

user_map = {}

async def handle_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    user_id = msg.from_user.id

    sent = await context.bot.forward_message(
        chat_id=OWNER_ID,
        from_chat_id=user_id,
        message_id=msg.message_id
    )

    user_map[sent.message_id] = user_id

    keyboard = [
        [InlineKeyboardButton("📲 Follow Instagram", url=IG_LINK)]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await context.bot.send_message(
        chat_id=user_id,
        text="✅ Pesan kamu sudah dikirim ke admin!\nTunggu balasan ya 👍",
        reply_markup=reply_markup
    )

async def handle_owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    if msg.reply_to_message:
        replied_id = msg.reply_to_message.message_id

        if replied_id in user_map:
            target = user_map[replied_id]

            await context.bot.copy_message(
                chat_id=target,
                from_chat_id=msg.chat_id,
                message_id=msg.message_id
            )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(MessageHandler(filters.ALL & ~filters.User(OWNER_ID), handle_user))
    app.add_handler(MessageHandler(filters.ALL & filters.User(OWNER_ID), handle_owner))

    app.run_polling()

if __name__ == "__main__":
    main()