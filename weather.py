import os
import requests
from dotenv import load_dotenv

load_dotenv()

KEY = os.getenv("OPENWEATHER_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):

    if not KEY:
        print("API key missing. Check your .env file.")
        return None

    try:
        response = requests.get(
            URL,
            params={
                "q": city,
                "appid": KEY,
                "units": "metric"
            },
            timeout=10
        )

    except requests.exceptions.RequestException as e:
        print("Network problem:", e)
        return None

    if response.status_code == 404:
        print("City not found.")
        return None

    if response.status_code == 401:
        print("Invalid API key.")
        return None

    if response.status_code != 200:
        print("API error:", response.status_code)
        return None

    return response.json()