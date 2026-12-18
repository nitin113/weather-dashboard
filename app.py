import requests


def get_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "Asia/Kolkata",
    }

    response = requests.get(url, params=params)

    weather_data = response.json()

    return weather_data


def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {"name": city, "count": 1, "language": "en", "format": "json"}

    response = requests.get(url, params=params)

    data = response.json()

    if "results" in data:
        return data["results"][0]

    return None


from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    city = ""
    error = ""
    weather = None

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

            else:
                error = "City not found. Please try again."

    return render_template("index.html", city=city, error=error, weather=weather)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
