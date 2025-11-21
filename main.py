import telebot
from settings import TG_API_TOKEN
from logic import quote

bot=telebot.TeleBot(TG_API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "hello")


@bot.message_handler(commands=['quote'])
def start(message):
    bot.send_message(message.chat.id, f"Цитата: {quote}")



@bot.message_handler(content_types=['sticker'])# ['audio', 'photo', 'voice', 'video', 'document', 'text', 'location', 'contact', 'sticker']
def sticker_handler(message):
    bot.reply_to(message, "ага, запомнил покажу что ты тут скидываешь твоим родителям")




bot.infinity_polling()
