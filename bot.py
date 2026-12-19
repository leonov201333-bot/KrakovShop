
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

PACKAGES = {
    50: "50 ⭐ Telegram Stars",
    100: "100 ⭐ Telegram Stars",
    250: "250 ⭐ Telegram Stars",
    500: "500 ⭐ Telegram Stars",
    1000: "1000 ⭐ Telegram Stars",
    2500: "2500 ⭐ Telegram Stars"
}


@bot.message_handler(commands=["start"])
def start(message):
    parts = message.text.split(maxsplit=1)

    if len(parts) > 1 and parts[1].startswith("stars_"):
        try:
            amount = int(parts[1].replace("stars_", ""))

            if amount in PACKAGES:
                bot.send_message(
                    message.chat.id,
                    f"🛍 **KrakovShop**\n\n"
                    f"Вы выбрали пакет:\n"
                    f"⭐ {PACKAGES[amount]}\n\n"
                    f"Спасибо за выбор!\n"
                    f"Ваш заказ пока в демонстрационном режиме.",
                    parse_mode="Markdown"
                )
                return

        except ValueError:
            pass

    bot.send_message(
        message.chat.id,
        "🛍 Добро пожаловать в KrakovShop!\n\n"
        "Выберите пакет Stars на нашем сайте:\n"
        "https://leonov201333-bot.github.io/KrakovShop/"
    )


@bot.message_handler(func=lambda message: True)
def other_messages(message):
    bot.send_message(
        message.chat.id,
        "Чтобы выбрать пакет Stars, откройте сайт KrakovShop ⭐"
    )


print("KrakovShop bot started!")
bot.infinity_polling()
