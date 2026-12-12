from datetime import date
today = date.today()
name = input("Enter your name: ").strip()

# To enter a valid birth year
while True:
    try:
        birth_year = int(input(f"Hello {name}, please enter your birth year: "))
    except ValueError:
        print("Birth year should be just numbers.")
        continue
    if 1900 <= birth_year <= today.year:
        break
    print("Enter a valid birth year.")

# To enter a valid day
while True:
    try:
        birth_day = int(input("Enter your birth day: "))
    except ValueError:
        print("Birth day should be just numbers and nothing else.")
        continue
    if 1 <= birth_day <= 31:
        break
    print("The birth day should be between 1 and 31.")

# To enter a valid month
while True:
    try:
        birth_month = int(input("Enter your birth month: "))
    except ValueError:
        print("Birth month should be just numbers.")
        continue
    if 1 <= birth_month <= 12:
        break
    print("The birth month should be between 1 and 12.")

birth_date = f"{birth_year}/{birth_month}/{birth_day}"
if birth_year == today.year:
    age = today.year-1-birth_year
else:
    age = today.year - birth_year
print(f"{name}, your birth date is {birth_date}.")
print(f"{name}, your name is {age}.")