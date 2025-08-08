mport telebot

# Your Bot Token
bot = telebot.TeleBot("8279345170:AAFyj90_rgEA2_acB16I8wGDmoaaYD4v0dw")

# Start and Help command handler
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Hey! I’m your bot and I’m working!")

# Handle all text messages
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"You said: {message.text}")

print("✅ Bot is running... Now go to Telegram and type /start to test.")

# Start polling (receives messages)
bot.polling()