import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

PACKAGES = {
    50: "50 ⭐ Telegram Stars",
    100: "100 ⭐ Telegram Stars",
    250: "250 ⭐ Telegram Stars",
    500: "500 ⭐ Telegram Stars"
}

@bot.message_handler(commands=["start"])
def start(message):
    parts = message.text.split(maxsplit=1)

    if len(parts) > 1 and parts[1].startswith("stars_"):
        try:
            amount = int(parts[1].replace("stars_", ""))
            if amount not in PACKAGES:
                raise ValueError

            bot.send_message(
                message.chat.id,
                f"🛍 KrakovShop\n\n"
                f"Выбран пакет: {PACKAGES[amount]}\n\n"
                "Заказ принят в демонстрационном режиме."
            )
            return
        except ValueError:
            pass

    bot.send_message(
        message.chat.id,
        "🛍 Добро пожаловать в KrakovShop!\n\n"
        "Выберите пакет на сайте и вернитесь сюда."
    )

bot.infinity_polling()
