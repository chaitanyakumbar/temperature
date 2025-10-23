temperature = float(input("enter the temperature "))
if temperature < 20:
    print("cold")
elif 20 <= temperature <= 30:
    print("normal")
else:
    print("hot")