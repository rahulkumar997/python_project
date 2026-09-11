list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
# first of all we convert the string to integer
numbers = [int(s) for s in list_of_strings]
result = [n % 2 == 0 for n in numbers]
print(numbers)
print(result)