# How to print the position of the Charecter ;
# print("Hello"[0])
# print("Hello"[4])
# How to check datatype
# print(type("Hello")) # for string Datatype
# print(type(123)) # for integer DataType
# print(type(123.45)) # for float datatype
# print(type(True)) # for Boolean datatype
# print the length of the name
# name_of_the_user = input("What is your name?")
# length_of_name = len(name_of_the_user)
# print(type("Number of latter in your name is:"))
# print(type(length_of_name))
# Some Arithmetic operators and mathematical
# print(3 + 5)
# print(3-5)
# print(3*4)
# print(3/4)
# print(3//4)
# print(3**4)
# print(3%4)
# height = 1.65 
# weight = 84

# # Write your code here.
# # Calculate the bmi using weight and height.
# bmi = weight / height ** 2

# print(bmi)
# Assignment operators
# score = 0
# score += 1
# print(score)
# F- String
# age = 12
# print(f"I am {age} year old")
# print(6 + 4 / 2 - (1*2))
# a = int("5") / int(2.7)
# print(a)

# make a tip calculator
print("Welcome to the tip calculator?")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15"))
people = int(input("How many people split the bill?"))
# bill_with_tip = bill + (bill * tip / 100)

# print(bill_with_tip)
# calculate the tip as  a percentage of the bill
tip_as_percent = tip/100
total_tip_amount = bill * tip_as_percent
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount = round(bill_per_person,2)
print(f"Each person should pay: ${final_amount}")



