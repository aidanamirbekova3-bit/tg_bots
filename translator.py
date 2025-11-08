import telebot
from deep_translator import GoogleTranslator

TOKEN = "8365686589:AAG-xZpbhkQdgsJ0rPAwrqPTztrcivgZqfM"
bot = telebot.TeleBot(TOKEN)

def translate_text(text:str, target_lang: str = 'kk')-> str:
    try:
        translator = GoogleTranslator(source= 'auto', target=target_lang)
        return translator.translate(text)
    except Exception as e:
        return f'{e}'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, f'Привет, напиши любой текст и его переводу')

@bot.message_handler(func=lambda message: True)
def message_translate(message):
    translated_text = translate_text(message.text)
    bot.reply_to(message, translated_text)

bot.polling(none_stop=True)

