import requests


def get_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code,apparent_temperature",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min",
        "timezone": "Asia/Kolkata",
        "forecast_days": 7,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        weather_data = response.json()
        print(weather_data)
        return weather_data

    except requests.exceptions.RequestException:
        return None


def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {"name": city, "count": 1, "language": "en", "format": "json"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if "results" in data:
            return data["results"][0]

        return None

    except requests.exceptions.RequestException:
        return None


def get_weather_condition(code):

    weather_conditions = {
        0: ("Clear Sky", "☀️"),
        1: ("Mainly Clear", "🌤️"),
        2: ("Partly Cloudy", "⛅"),
        3: ("Cloudy", "☁️"),
        45: ("Foggy", "🌫️"),
        48: ("Foggy", "🌫️"),
        51: ("Drizzle", "🌦️"),
        53: ("Drizzle", "🌦️"),
        55: ("Drizzle", "🌦️"),
        61: ("Rainy", "🌧️"),
        63: ("Rainy", "🌧️"),
        65: ("Heavy Rain", "🌧️"),
        71: ("Snowy", "❄️"),
        73: ("Snowy", "❄️"),
        75: ("Heavy Snow", "❄️"),
        95: ("Thunderstorm", "⛈️"),
        96: ("Thunderstorm", "⛈️"),
        99: ("Thunderstorm", "⛈️"),
    }

    return weather_conditions.get(code, ("Unknown", "❓"))


from flask import Flask, render_template, request
from datetime import datetime


def get_day_name(date_string):
    date_object = datetime.strptime(date_string, "%Y-%m-%d")
    return date_object.strftime("%A")


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    city = ""
    error = ""
    weather = None
    condition = None
    icon = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if city == "":
            error = "Please enter a city name"

        else:
            city_data = get_coordinates(city)

            if city_data:
                latitude = city_data["latitude"]
                longitude = city_data["longitude"]

                weather = get_weather(latitude, longitude)

                if weather:
                    print(weather["daily"])
                    weather_code = weather["current"]["weather_code"]
                    condition, icon = get_weather_condition(weather_code)

                else:
                    error = "Unable to fetch weather. Please check your internet connection."
            else:
                error = "City not found or unable to connect. Please try again."

    return render_template(
        "index.html",
        city=city,
        error=error,
        weather=weather,
        condition=condition,
        icon=icon,
        forecast=weather["daily"] if weather else None,
        get_day_name=get_day_name,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
