import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🛍 Добро пожаловать в KrakovShop!\n\n"
        "Магазин Telegram Stars скоро откроется."
    )

@bot.message_handler(func=lambda message: True)
def other(message):
    bot.send_message(message.chat.id, "Используй команду /start")

bot.infinity_polling()
