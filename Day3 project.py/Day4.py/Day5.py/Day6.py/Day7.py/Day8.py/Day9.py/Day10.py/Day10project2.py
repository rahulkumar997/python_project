# cal="""_____________________
# |  _________________  |
# | | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
# | |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
# |  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
# | | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
# | |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
# | | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
# | |___|___|___| |___| | | |  \ '.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ '.___.'\  | |
# | | 1 | 2 | 3 | | x | | | |   '._____.'  | || ||____|  |____|| || |  |________|  | || |   '._____.'  | |
# | |___|___|___| |___| | | |              | || |              | || |              | || |              | |
# | | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
# | |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
# |_____________________|
# """
# print(cal)
# def add(n1, n2):
#     return n1 + n2
# # Write out the three function and operation(add, subtract, multiply, divide) 
# def subtract(n1, n2):
#     return n1 - n2
# def multiply(n1, n2):
#     return n1 * n2
# def divide(n1, n2):
#     return n1/n2

def add(numbers):
    total = 0
    for num in numbers:
        total += num
    return total


def subtract(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        result -= num
    return result


def multiply(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result


def divide(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        result /= num
    return result


print("Simple Calculator")
print("Operations: +  -  *  /")

choice = input("Enter operation: ")

nums = input("Enter multiple numbers separated by space: ").split()

numbers = []
for n in nums:
    numbers.append(float(n))

if choice == "+":
    print("Result:", add(numbers))

elif choice == "-":
    print("Result:", subtract(numbers))

elif choice == "*":
    print("Result:", multiply(numbers))

elif choice == "/":
    print("Result:", divide(numbers))

else:
    print("Invalid operation")