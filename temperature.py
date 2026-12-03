
temp = input("Enter temperature: in 'C' or 'F' ")

if temp.startswith("F"):
    fahrenheit = float(temp[1:])
    celsius = (fahrenheit - 32) * 5 / 9

    print(f"{temp} Fahrenheit is converted to {celsius:.2f} Celsius")

elif temp.startswith("C"):
    celsius = float(temp[1:])
    fahrenheit = (celsius * 9 / 5) + 32

    print(f"{temp} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")

else:
    print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")


