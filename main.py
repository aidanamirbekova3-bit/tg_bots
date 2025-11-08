import telebot
import random
import datetime

TOKEN = "8492514575:AAFrjoZMgFC-LtTFjdw0scMT3zws6EFaJnc"
bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, f'Hello, {message.from_user.first_name}!')

@bot.message_handler(commands=['random'])
def send_random(message):
    bot.send_message(message.chat.id, f'Рандомное число 1-5-{random.randint(1, 5)}')

@bot.message_handler(commands=['date'])
def send_date(message):
    bot.send_message(message.chat.id, f'Сегодняшняя дата:{datetime.datetime.now()}')

# @bot.message_handler(func=lambda message: True)
# def echo(message):
#     bot.send_message(message.chat.id, message.text)

#HomeWork
#1
inspiration = [
    '«Что разум человека может постигнуть и во что он может поверить, того он способен достичь» – Наполеон Хилл',
    '«Ни разу не упасть — не самая большая заслуга в жизни. Главное — каждый раз подниматься»',
    '«Жизнь — это 10% того, что с тобой происходит, и 90% того, как ты на это реагируешь» ',
    '«В конце жизни важны не прожитые годы, а то, как вы их прожили»'
    '«Логика может привести вас от пункта А к пункту Б, а воображение — куда угодно» – Альберт Эйнштейн',
    '«Сложно бывает начать действовать, всё остальное зависит только от упорства» – Амелия Эрхарт',
    '«Неудача — это просто возможность начать снова, на этот раз более разумно» – Генри Форд',
    '«Бойся гнева терпеливого человека» ',
    '«Если до вашей планки не дотягиваются, это не повод ее занижать»',
    '«Чем тяжелей тропа, тем сильнее ты становишься после ее преодоления»'
]

@bot.message_handler(commands=['Цитата'])
def send_random(message):
    bot.send_message(message.chat.id, random.choice(inspiration))

#2
color_combos = [
    "Лаванда 💜 — Персик 🍑 — Кремовое золото ✨",
    "Молочный ☁️ — Хаки 🌿 — Пудровый 🌸",
    "Чёрный 🖤 — Мятный 💚 — Серебро 💎",
    "Небесный 💙 — Слоновая кость 🤍 — Лимонный 💛",
    "Терракотовый 🧡 — Оливковый 💚 — Бежевый 🤎",
]

@bot.message_handler(commands=['colorcombo'])
def send_colorcombo(message):
    bot.send_message(message.chat.id, f"🎨 Палитра дня:{random.choice(color_combos)}")

bot.polling()

