while True:
    leap_year = int(input("Enter a year:"))
    if leap_year % 4 == 0:
        print(f"{leap_year} is a leap year")
    elif leap_year % 100 == 0:
        print(f"{leap_year} is not a leap year")
    elif leap_year % 400 == 0:
        print(f"{leap_year} is a leap year")
    else:
        print(f"{leap_year} is not a leap year")
    should_continue = input("Do you want to continue? Type 'Yes' or 'No': ")
    if should_continue == "Yes":
        continue
    else:
        print("Goodbye")
        break