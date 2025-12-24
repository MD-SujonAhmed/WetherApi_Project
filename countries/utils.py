import requests
from django.conf import settings

def get_weather_by_country(country):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": country,
        "appid": settings.WEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return None

    data = response.json()

    return {
        "country": country,
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"]
    }
