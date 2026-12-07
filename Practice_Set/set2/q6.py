day=int(input("Enter day :"))
month=int(input("Enter month :"))
year=int(input("Enter year :"))

leap_year = False
if year <0:
    print("Invalid year")
else:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        leap_year = True

    if month < 1 or month > 12:
        print("Invalid month")
    else:
        if month in [1, 3, 5, 7, 8, 10, 12]:
            max_days = 31
        elif month in [4, 6, 9, 11]:
            max_days = 30
        elif month == 2:
            max_days = 29 if leap_year else 28

        if day < 1 or day > max_days:
            print("Invalid day")
        else:
            print(f"Date: {day}/{month}/{year}")
            print("Leap Year:", "Yes" if leap_year else "No")
            print("Valid Date:", "Yes" if (1 <= month <= 12 and 1 <= day <= max_days) else "No")
