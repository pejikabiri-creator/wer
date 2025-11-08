#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
import sqlite3
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"
DATABASE = "bot_data.db"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS messages(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tg_id INTEGER,
        chat_id INTEGER,
        message_id INTEGER,
        timestamp INTEGER
    )""")
    conn.commit()
    conn.close()

def db_execute(query, params=()):
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute(query, params)
    conn.commit()
    conn.close()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Bot is running successfully!")

async def log_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if msg and update.effective_user and not update.effective_user.is_bot:
        db_execute(
            "INSERT INTO messages (tg_id, chat_id, message_id, timestamp) VALUES (?, ?, ?, ?)",
            (msg.from_user.id, msg.chat.id, msg.message_id, int(time.time()))
        )

def main():
    init_db()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), log_message))
    logger.info("Bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
