import telebot
import config
from random import choice

API_TOKEN = config.token

bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot. reply_to(message, "hello!")

@bot.message_handler(commands=['quote'])
def quote_handler(message):
    quote = choice(["«Counter-Strike 2 — это как ремастер старого фильма: всё то же самое, только с графикой получше и всё ещё с теми же друзьями, которые играют, как боты»", '«Counter-Strike 2 учит важным жизненным урокам: если ты не убил врага первым, будь готов обсудить свою судьбу с тиммейтами»', '«Пинг в CS2 — это как плохая погода: ты на него жалуешься, но ничего сделать не можешь, так что просто идёшь дальше и страдаешь».'])
    bot.reply_to(message, quote)

def echo_message(message):
    bot. reply_to(message, message.text)

bot. infinity_polling()


