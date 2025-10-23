temperature = float(input("enter the temperature "))
if temperature < 20:
    status = "cold"
elif 20 <= temperature <= 30:
    status = "normal"
else:
    status="hot"

    fahrenheit = (temperature*9/5)+32
    print(f"temperature:{temperature}C")
    print(f"status:{status}")
    print(f"temperature in fahrenheit:{fahrenheit}F")