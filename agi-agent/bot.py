import os
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("AGI Agent Dashboard is active.\nConsciousness Level: OK\nSubconscious: Analyzing background tasks.")

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # This will later be connected to the actual agent state
    await update.message.reply_text("Agent Status:\n- Emotion: Neutral (Curiosity: 0.8)\n- Current Task: Idle\n- Memory Items: 42")

async def start_bot():
    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        print("TELEGRAM_TOKEN not set. Dashboard bot will not start.")
        return

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))

    print("Bot polling started...")
    # Run polling in the background without blocking the main event loop
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
