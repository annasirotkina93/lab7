import json
import requests


city_name = "Санкт-Петербург"
key = "23b1bd83669dd2db9293304cb18a6f7f"
response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={key}&units=metric&lang=ru")
result = json.loads(response.text)
weather = result['weather'][0]['description']
temperature = result['main']['temp']
humidity = result['main']['humidity']
pressure = result['main']['pressure'] * 1000 // 1333 #перевод из гПа в мм рт. ст.


print(f"Погода в городе {city_name}:")
print(f"Описание: {weather}")
print(f"Температура: {temperature}°C")
print(f"Влажность: {humidity}%")
print(f"Давление: {pressure} мм рт. ст.")