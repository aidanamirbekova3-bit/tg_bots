from email import message

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = '8586884739:AAEnM7rmaQJzIl14qkas608gguTxSEXAYrk'
bot = telebot.TeleBot(TOKEN)

def calc_keyboard(expression= ''):
    markup = InlineKeyboardMarkup(row_width=4)

    buttons = [
        '7','8','9','/',
        '4','5','6','*',
        '1','2','3','-',
        '0','.','=','+'
    ]
    row = []
    for b in buttons:
        row.append(InlineKeyboardButton(b, callback_data=b))
        if len(row) == 4:
            markup.row(*row)
            row = []
    markup.add(InlineKeyboardButton('🗑️Очистить', callback_data = 'clear'))
    markup.add(InlineKeyboardButton('🔙Удалить', callback_data = 'back'))
    markup.add(InlineKeyboardButton('Тема🎨', callback_data = 'back'))
    markup.add(InlineKeyboardButton('Язык🌐', callback_data = 'back'))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        '🧮Привет! Это калькулятор.\n Нажимай кнопки ниже👇🏻',
        reply_markup = calc_keyboard()
    )
@bot.callback_query_handler(func=lambda call: True)
def callback_calc(call):
    try:
        # получаем текущее выражение (если есть)
        if not hasattr(callback_calc, "expression"):
            callback_calc.expression = ""

        data = call.data

        if data == "clear":
            callback_calc.expression = ""
        elif data == "back":
            callback_calc.expression = callback_calc.expression[:-1]
        elif data == "=":
            try:
                result = str(eval(callback_calc.expression))
                callback_calc.expression = result
            except Exception:
                result = "Ошибка"
                callback_calc.expression = ""
            bot.edit_message_text(
                f"Результат: {result}",
                call.message.chat.id,
                call.message.message_id,
                reply_markup=calc_keyboard(callback_calc.expression)
            )
            return
        else:
            callback_calc.expression += data

        bot.edit_message_text(
            callback_calc.expression or "0",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=calc_keyboard(callback_calc.expression)
        )
        bot.answer_callback_query(call.id)
    except Exception as e:
        print(e)

bot.polling(none_stop=True)



