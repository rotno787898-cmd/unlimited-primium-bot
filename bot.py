import telebot

bot = telebot.TeleBot("8480778355:AAGWwlqePwy-YIH3nGTFWKKDPmr-eX-Aqhc")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Assalamu Alaikum Malik! Bot Successfully Running!")

print("Bot is running...")
bot.infinity_polling()
