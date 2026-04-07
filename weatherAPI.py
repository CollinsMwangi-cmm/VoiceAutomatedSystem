from dotenv import load_dotenv
import requests
import os

load_dotenv()


def get_current_weather(city):
    API_KEY = os.getenv("WEATHER_API_KEY")
    URL = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(URL, params=params).json()

    if response["cod"] == 200:
        temp = response["main"]["temp"]
        humidity = response["main"]["humidity"]
        description = response["weather"][0]["description"]
        return f"The weather in {city} is {temp}°C with a humidity of {humidity}% and {description}."
    else:
        return f"I couldn't find the weather data for {city}."