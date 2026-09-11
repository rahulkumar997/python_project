# How to fix the using the ( The `try` and `except` blocks in Python are used for error handling.
#try and except ) method to avoid the error of the user inputing a string insted of the number.
# The `try:` block in Python is used to enclose the code that may potentially raise an exception. It
# allows you to test a block of code for errors while providing a way to handle the exceptions that
# may occur during the execution of that code.
try:
    age = int(input("What is your age?"))
# The `except` block in Python is used to catch and handle specific exceptions that may occur within
# the corresponding `try` block. In this case, the `except ValueError` block is catching the
# `ValueError` exception that is raised when the user inputs a string instead of a number when trying
# to convert it to an integer using `int(input())`.
except ValueError:
    print("Please enter a valid number for age")
    age = int(input("What is your age?"))
    if age >= 18:
        print("You can drive")
    else:
        print("you cannot drive")
