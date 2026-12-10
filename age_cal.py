name = input("Enter your name: ")
while True:
    birth_year = int(input(f"{name} enter your birth year:"))
    if 1900 <= birth_year <= 2026:
        break
    print("Invalid birth_year. Please enter your real birth year.")
age = 2026 - birth_year
print(f"Your age is {age}.")
