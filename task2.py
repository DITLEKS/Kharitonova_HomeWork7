import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('API_KEY')

city = input("Введите название города: ")

response = requests.get(
    'https://api.openweathermap.org/data/2.5/weather',
    params={
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }
)

if response.status_code == 200:
    data = response.json()
    print(f"Город: {data['name']}")
    print(f"Температура: {data['main']['temp']}°C")
    print(f"Описание: {data['weather'][0]['description']}")
else:
    print(f"Ошибка: {response.status_code}")
