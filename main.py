
from weather import get_weather
from forecast import get_forecast

def main():

    print("================================")
    print("       LIVE WEATHER APP")
    print("================================")

    while True:

        city = input("\nEnter city name (blank to exit): ").strip()

        if not city:
            print("Thank you for using Weather App!")
            break

        data = get_weather(city)

        if data:

            print("\n========== CURRENT WEATHER ==========")

            print("City:", data.get("name", city))

            print(
                "Temperature:",
                data.get("main", {}).get("temp", "N/A"),
                "°C"
            )

            print(
                "Humidity:",
                data.get("main", {}).get("humidity", "N/A"),
                "%"
            )

            weather = data.get("weather", [{}])[0]

            print(
                "Description:",
                weather.get("description", "N/A")
            )

            print(
                "Wind Speed:",
                data.get("wind", {}).get("speed", "N/A"),
                "m/s"
            )

            get_forecast(city)

if __name__ == "__main__":
    main()