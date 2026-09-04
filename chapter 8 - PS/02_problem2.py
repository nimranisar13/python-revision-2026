#Write a python program using function to convert Celsius to Fahrenheit.

#F = (°C × 1.8) + 32.

user = int(input("enter your temp: "))
def tempConverter():
    f = (user * 1.8) + 32
    print(round(f, 2))
    return

tempConverter()