import json

weather_data = """
{
    "city": "Lucknow",
    "temperature": 28,
    "humidity": 45,
    "wind_speed": 12,
    "condition": "Sunny"
}
"""

data = json.loads(weather_data)

print(data["city"])
print(data["temperature"])
print(data["humidity"])
print(data["condition"])
