name = input("Enter your first and second name: ")

space = name.find(" ")

first = name[:space].capitalize()
last = name[space + 1:].capitalize()

print(f"Hi {first}, {last}")