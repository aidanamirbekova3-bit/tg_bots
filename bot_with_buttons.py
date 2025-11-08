import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import random

TOKEN = "8406757317:AAHwht4QBrGUZY1RlDG3dTPGys9ZpRF27Ys"
bot = telebot.TeleBot(TOKEN)

# --- Наборы идей ---
ideas = {
    "design": [
        "Создай коллекцию, вдохновлённую природными текстурами 🌿",
        "Разработай плакат в стиле Баухаус 🎨",
        "Сделай модный лук, основанный на образе птицы 🕊️",
        "Придумай логотип, основанный на геометрических формах ⭕️⬛️🔺",
        "Сделай одежду с элементами архитектуры 🏙️"
    ],
    "art": [
        "Нарисуй портрет эмоции без лица 😶",
        "Создай арт на тему 'тишина в шуме' 🌌",
        "Попробуй изобразить запах красками 🌺",
        "Сделай коллаж из газетных вырезок 🗞️",
        "Придумай арт-объект из ненужных вещей ♻️"
    ],
    "project": [
        "Создай мини-проект '7 дней — 7 идей' 📅",
        "Разработай капсульную коллекцию по мотивам фильма 🎬",
        "Сделай постеры о будущем города 🏙️",
        "Организуй онлайн-выставку своих работ 💻",
        "Создай бренд с философией 'медленной моды' 🐢"
    ],
    "random": [
        "Нарисуй музыку 🎵",
        "Придумай одежду для персонажа из игры 🎮",
        "Создай аксессуар из необычного материала 🧷",
        "Опиши будущее моды через 50 лет 🚀",
        "Сделай дизайн, который пахнет воспоминаниями 💭"
    ]
}

# --- Главное меню ---
def main_menu():
    markup = InlineKeyboardMarkup()
    markup.row(
        InlineKeyboardButton("🎨 Идея для дизайна", callback_data="design"),
        InlineKeyboardButton("🖌️ Арт-идея", callback_data="art")
    )
    markup.row(
        InlineKeyboardButton("💡 Проект", callback_data="project"),
        InlineKeyboardButton("🎲 Случайная", callback_data="random")
    )
    return markup

# --- Команда /start ---
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Привет! Я — бот-генератор идей.\nВыбери категорию:",
        reply_markup=main_menu()
    )

# --- Обработка нажатий на кнопки ---
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    category = call.data
    if category in ideas:
        idea = random.choice(ideas[category])
        bot.send_message(call.message.chat.id, f"✨ {idea}")
    bot.answer_callback_query(call.id)

# --- Запуск ---
print("✅ Бот запущен. Нажми Ctrl+C для остановки.")
bot.polling(none_stop=True)

