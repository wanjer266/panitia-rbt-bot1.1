import os
from telegram.ext import Updater, CommandHandler

# Token Telegram (kau boleh guna env var di Render, atau letak terus di sini)
TOKEN = os.getenv("BOT_TOKEN", "8334807197:AAFxJKaUZGU1puyz206TfGx3iLvm4-ohfzs")

# Command /start
def start(update, context):
    update.message.reply_text(
        "📂 *Bot Panitia RBT UTHM*\n\n"
        "Hai! 👋\n"
        "Berikut pautan fail panitia RBT yang boleh diakses oleh semua:\n\n"
        "👉 [Klik sini untuk buka Google Drive Panitia RBT]"
        "(https://drive.google.com/drive/folders/12clIWH8i-PT7IhyJIO7s7qIk6UZivU_H?usp=sharing)\n\n"
        "Guna /help untuk arahan lain.",
        parse_mode="Markdown"
    )

# Command /help
def help_command(update, context):
    update.message.reply_text(
        "🧠 *Arahan tersedia:*\n"
        "/start - Dapatkan pautan fail panitia\n"
        "/help - Senarai arahan",
        parse_mode="Markdown"
    )

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("help", help_command))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
