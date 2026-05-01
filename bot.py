from telegram import Update
from telegram.ext import Application, MessageHandler, filters
import os

TOKEN = os.getenv("TOKEN")
SOURCE = -1001395363861
TARGET = -1003904791130

async def forward_proxy(update: Update, context):
    try:
        msg = update.message or update.channel_post
        if msg and msg.chat_id == SOURCE:
            await msg.forward(TARGET)
            print("✅ New MT Proxy Forwarded!")
    except:
        pass

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, forward_proxy))

print("🚀 TM Proxy Master Bot Running...")
app.run_polling()
