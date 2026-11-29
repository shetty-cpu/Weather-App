# 🌦️ Live Weather App

A Python-based Live Weather Application that fetches real-time weather information and provides a 5-day weather forecast for any supported city using the OpenWeather API.

## ✨ Features

- Search weather by city name.
- Display current temperature in Celsius.
- Show humidity and wind speed.
- Display current weather conditions.
- Provide a 5-day weather forecast.
- Handle invalid city names.
- Secure API key management using environment variables.

## 🛠️ Technologies Used

- Python
- OpenWeather API
- Requests
- Python-dotenv

## 📂 Project Structure


Weather-App/
│
├── main.py
├── weather.py
├── forecast.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md


## ⚙️ Installation

**1. Clone the repository**


git clone https://github.com/shetty-cpu/Weather-App.git

**2. Navigate to the project directory**

cd Weather-App


**3. Install dependencies**

pip install -r requirements.txt


**4. Configure your API key**

Create a `.env` file in the project directory.

Add your OpenWeather API key:

OPENWEATHER_KEY=your_api_key_here

Get an API key from [OpenWeather](https://openweathermap.org/api).

**5. Run the application**

python main.py

## 🖥️ Sample Output

================================
       LIVE WEATHER APP
================================

Enter city name: Mangalore

========== CURRENT WEATHER ==========

City: Mangalore
Temperature: 32.48 °C
Humidity: 62 %
Description: haze
Wind Speed: 2.57 m/s

========== 5 DAY FORECAST ==========

## 🔐 Security

The `.env` file is excluded using `.gitignore` to prevent exposing private API credentials.

Never upload your API key to GitHub.

## 👩‍💻 Author

**Sharanya P Shetty**

GitHub: shetty-cpu