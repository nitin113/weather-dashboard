# Weather Information Program

# Taking user input
city = input("Enter city name: ")

temperature = float(input("Enter temperature: "))

humidity = int(input("Enter humidity: "))

wind_speed = float(input("Enter wind speed: "))


# Displaying weather report
print("\nWeather Report")

print("City:", city)

print(f"Today's temperature in {city} is {temperature}°C")

print("Humidity:", humidity, "%")

print("Wind Speed:", wind_speed, "km/h")