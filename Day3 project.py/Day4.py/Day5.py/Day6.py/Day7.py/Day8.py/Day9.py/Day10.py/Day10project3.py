def add(n1, n2):
    return n1 + n2
# Write out the three function and operation(add, subtract, multiply, divide) 
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1/n2
# CREATE A Dictionary to map the operation symbol
operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}
# print("simple calculator")
# print("operations: + - * /")
# choice = input("Enter operation:")
# num1 = float(input("Enter the First Number:"))
# num2 = float(input("Enter the Second Number:"))
# if choice in operations:
#     result = operations[choice](num1, num2)
#     print("Result:", result)
# else:
#     print("Invalid operations")
# If user want to continue with the result
# while True:
#     next_operation = input("Enter next operation or 'exit' to stop:")
#     if next_operation == "exit":
#         print("Goodbye!")
#         pass
#     else:
#         num3 = float(input("Enter the next number:"))
#         if next_operation in operations:
#             result = operations[next_operation](result, num3)
#             print("Result:", result)

num1 = float(input("Enter the first Number:"))
for symbol in operations:
    print(symbol)
operation_symbol = input("Enter the Operation Symbol:")
num2 = float(input("Enter the Second Number:"))
answer = operations[operation_symbol](num1, num2)
print(f"{num1} {operation_symbol} {num2} = {answer}")
# choice = input(f"Type 'yes' to continue calculating with {answer}, or type 'no' to start a new calculating")
choice = input(
        f"Type 'yes' to continue calculating with {answer}, "
        f"or type 'no' to exit: "
    )
# while choice == "yes":
#     operation_symbol = input("Enter the operation symbol:")
#     num3 = float(input("Enter the next number:"))
#     answer = operations[operation_symbol](answer, num3)
#     print(f"{answer} {operation_symbol} {num3}")
    
if choice == "yes":
    num1 = answer
else:
    should_continue = False
    print("Goodbye!")