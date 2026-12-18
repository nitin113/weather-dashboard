def check_temperature(temperature):
    if temperature >= 35:
        print("very hot Weather")
    elif temperature >= 25:
        print("hot Weather")
    elif temperature >= 15:
        print("pleasant Weather")
    elif temperature < 15:
        print("cold Weather")


while True:
    temperature = input("Enter the temperature 'exit': ")
    if temperature.lower() == "exit":
        print("Weather checking stopped!")
        break

    check_temperature(float(temperature))
