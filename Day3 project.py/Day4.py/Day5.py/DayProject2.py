# Password Generator Project
import random
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
number = ['0','1','2','3','4','5','6','7','8','9']
symbol = ['!','@','#','$','%','^','&','*','(',')']
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many latter would you like in your password?\n"))
nr_symbol = int(input("How many symbol would you like in your password?\n"))
nr_number = int(input("How many number would you like in your password?\n"))
# password = ""
# for i in range(0 , nr_letters):
#     password += random.choice(letters)
# for i in range(0, nr_symbol):
#     password += random.choice(symbol)
# for i in range(0 , nr_number):
#     password += random.choice(number)
# print(password)

#Using the Shuffle Function to the password generator 
password_list = []
# create a list of password
for i in range(0 , nr_letters):
    password_list += random.choice(letters)
for i in range(0, nr_symbol):
    password_list += random.choice(symbol)
for i in range(0 , nr_number):
    password_list += random.choice(number)
print(password_list)
random.shuffle(password_list)
print(password_list)
password = ""
for char in password_list:
    password += char
print(f"Your password is: {password}")