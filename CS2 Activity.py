def convert_to_celsius(temp, unit):
    if unit == "fahrenheit":
        return (temp - 32) * 5/9
    elif unit == "kelvin":
        return temp - 273.15
    else:  # already Celsius
        return temp

def check_temperature_status(temp_celsius):
    if temp_celsius < 0:
        return "Too cold!"
    elif 0 <= temp_celsius <= 35:
        return "Safe temperature."
    else:
        return "Too hot!"

# Main program
unit = input("Choose a unit of measurement (Celsius, Fahrenheit, Kelvin): ").strip().lower()

if unit not in ["celsius", "fahrenheit", "kelvin"]:
    print("Invalid")
    exit()

try:
    temp = float(input(f"Enter the temperature in {unit.capitalize()}: "))
except ValueError:
    print("Invalid temperature input!")
    exit()

temp_celsius = convert_to_celsius(temp, unit)
status = check_temperature_status(temp_celsius)

print(status)
