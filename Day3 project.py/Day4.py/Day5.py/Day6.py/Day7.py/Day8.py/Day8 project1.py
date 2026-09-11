'''Create a function called life_in_weeks() using maths and f-Strings that tells us how many weeks we have left, if we live until 90 years old.
It will take your current age as the input and output a message with our time left in this format:'''
def life_in_weeks(age):
    years_left = 90 - age
    days_left = years_left * 365
    weeks_left = years_left * 52
    months_left = years_left * 12
    print(f"you have {days_left} days, {weeks_left} weeks, and {months_left}")
life_in_weeks(56)