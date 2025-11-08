import requests
import telebot

TOKEN = '8578176108:AAEUTlJZ2JYmX75GHFfC61r1Nz_0d5VreZw'
WEATHER_API_KEY = '72bdf69b061be33ec69e82f3d230c2e0'
bot = telebot.TeleBot(TOKEN)

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ru"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(data)
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather_desc = data['weather'][0]['description']
        temp_min = data['main']['temp_min']
        temp_max = data['main']['temp_max']
        sunrise = data['sys']['sunrise']
        sunset = data['sys']['sunset']
        feels_like = data['main']['feels_like']
        sea_level = data['main']['sea_level']


        return (f'Погода в {city.capitalize()}\n'
                f'Температура: {temp} C\n'
                f'Ощущается как: {feels_like} C\n'
                f'Влажность: {humidity} %\n'
                f'Ветер: {wind_speed} m/s\n'
                f'Описание: {weather_desc}\n'
                f'Минимальная температура: {temp_min} C\n'
                f'Максимальная температура: {temp_max} C\n'
                f'Восход: {sunrise}\n'
                f'Закат: {sunset}\n'
                f'{sea_level}метров над уровнем моря')
    elif response.status_code == 404:
        return 'город не найден'
    else:
        return f'Ошибка - {response.status_code}-{response.json().get("message")}'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, f'Привет {message.from_user.first_name}')

@bot.message_handler(commands=['weather'])
def weather_command(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        bot.reply_to(message, 'Введите город. Пример: /weather Москва')
    else:
        city = args[1]
        weather_info = get_weather(city)
        bot.send_message(message.chat.id, weather_info)

bot.infinity_polling()
