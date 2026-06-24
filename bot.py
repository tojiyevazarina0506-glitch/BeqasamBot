from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
    ContextTypes
)

import yt_dlp
import os


TOKEN = "8993935131:AAFZNh9cYe62UzsrTGPO1oyAaeqHpAowWRM"


# /start + MENU
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [InlineKeyboardButton("🎵 Qo‘shiq topish", callback_data="music")],
        [InlineKeyboardButton("📥 Video yuklash", callback_data="video")],
        [InlineKeyboardButton("ℹ️ Yordam", callback_data="help")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "🎧 Beqasam Botga xush kelibsiz!",
        reply_markup=reply_markup
    )


# BUTTONLAR ISHLASHI
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    if query.data == "music":
        await query.message.reply_text("🎵 Qo‘shiq yuboring (audio yoki video)")

    elif query.data == "video":
        await query.message.reply_text("📥 Instagram/YouTube link yuboring")

    elif query.data == "help":
        await query.message.reply_text("ℹ️ Audio, video yoki link yuboring")


# VIDEO DOWNLOAD
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if "instagram.com" in text or "youtube.com" in text or "youtu.be" in text:

        await update.message.reply_text("⏳ Video yuklanmoqda...")

        ydl_opts = {
            "format": "mp4",
            "outtmpl": "video.%(ext)s"
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([text])

            await update.message.reply_video(
                video=open("video.mp4", "rb"),
                caption="✅ Tayyor"
            )

            os.remove("video.mp4")

        except:
            await update.message.reply_text("❌ Xatolik yuz berdi")

    else:
        await update.message.reply_text("❗ Link yuboring")


# APP
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.TEXT, handle_text))

app.run_polling()