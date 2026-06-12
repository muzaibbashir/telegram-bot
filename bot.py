from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import random

TOKEN = "8712154301:AAG0qiUrorE6NgUe2QLjMqRIJX_YHKwBW5Y"

emojis = ["🌚","👅","😆","👄","🫦","🫵","❌","🫥","😅","💔","😮"]

def e():
    return random.choice(emojis)

def reply_logic(text):
    text = text.lower()

    if "hi" in text or "hello" in text:
        return random.choice([
            f"hey 😆 {e()}",
            f"hello 👄 {e()}",
            f"hi there 🌚"
        ])

    if "name" in text:
        return random.choice([
            f"my name is Neha 👄 {e()}",
            f"Neha here 🫦",
        ])

    if "love" in text:
        return random.choice([
            f"💔 why so serious {e()}",
            f"come closer 🫦 {e()}",
        ])

    return random.choice([
        f"hmm 😅 {e()}",
        f"tell me more 👄",
        f"okay 🌚",
        f"interesting 🫥 {e()}"
    ])

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text
    await update.message.reply_text(reply_logic(msg))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, reply))

app.run_polling()
