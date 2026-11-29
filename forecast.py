
import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

KEY = os.getenv("OPENWEATHER_KEY")

URL = "https://api.openweathermap.org/data/2.5/forecast"

def get_forecast(city):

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

    except requests.exceptions.RequestException:
        print("Network problem. Check your connection.")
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

    data = response.json()

    daily_forecast = {}

    for item in data.get("list", []):
        date = item["dt_txt"].split(" ")[0]

        # Choose the forecast closest to 12 noon
        if date not in daily_forecast:
            daily_forecast[date] = item
        else:
            current_time = datetime.strptime(
                daily_forecast[date]["dt_txt"], "%Y-%m-%d %H:%M:%S"
            )
            new_time = datetime.strptime(
                item["dt_txt"], "%Y-%m-%d %H:%M:%S"
            )

            if abs((new_time.hour - 12)) < abs((current_time.hour - 12)):
                daily_forecast[date] = item

    print("\n========== 5 DAY FORECAST ==========")

    for date, item in list(daily_forecast.items())[:5]:

        temperature = item["main"]["temp"]
        description = item["weather"][0]["description"]

        print(f"\nDate: {date}")
        print(f"Temperature: {temperature} °C")
        print(f"Description: {description}")

    return daily_forecast