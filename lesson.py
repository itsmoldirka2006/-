import requests
import telebot
from telebot import types

telegrambot = "8950070144:AAG69Azi3RNhuEhatHmM3Lt1hqe0ERXt1uI"
weather_API_key = "72cf2295031a433a860144505260110"

bot = telebot.TeleBot(telegrambot)


def get_weather(city):
try:
url = f'http://api.weatherapi.com/v1/forecast.json?key={"72cf2295031a433a860144505260110"}&q={city}&days=3&lang=ru'
response = requests.get(url)
data = response.json()

if 'error' in data:
return '❌ Город не найден. Проверьте правильность написания!'

location = data['location']['name']
country = data['location']['country']
current = data['current']

weather_report = (
f'🌍 *Погода в {location} ({country})*\n'
f'• Описание: {current["condition"]["text"]}\n'
f'• Температура: {current["temp_c"]} °C\n'
f'• Влажность: {current["humidity"]}%\n'
f'• Скорость ветра: {current["wind_kph"]} км/ч\n\n'
f'📅 *Прогноз на 3 дня:*\n'
)

for day in data['forecast']['forecastday']:
date = day['date']
avg_temp = day['day']['avgtemp_c']
condition = day['day']['condition']['text']
weather_report += (
f'• {date}: {condition}, средняя темп. {avg_temp} °C\n'
)

return weather_report

except requests.exceptions.RequestException:
return '⚠️ Ошибка соединения с сервером погоды.'


@bot.message_handler(commands=['start'])
def send_welcome(message):
markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
btn1 = types.KeyboardButton('Астана')
btn2 = types.KeyboardButton('Алматы')
btn3 = types.KeyboardButton('Москва')
markup.add(btn1, btn2, btn3)

bot.reply_to(
message,
'Здравствуйте! Нажмите на кнопку ниже или введите название любого города:',
reply_markup=markup,
)


@bot.message_handler(func=lambda message: True)
def send_weather(message):
city = message.text.strip()
weather_report = get_weather(city)
bot.reply_to(message, weather_report, parse_mode='Markdown')


bot.polling()