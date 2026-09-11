'''Prime Number Checker
Prime numbers are numbers that can only be cleanly divided by themselves and 1. Wikipedia  
You need to write a function called is_prime() that checks whether if the number passed into it is a prime number or not.  It should return True or False.'''
# def is_prime(num):
#     if num > 1:
#         for i in range(2, num):
#             if (num % i) == 0:
#                 return False
#             else:
#                 return True
#     else:
#         return False
#     print(is_prime(11))
# is_prime(11)
def is_prime(num):
    # num = int(input("Enter a Number:"))
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                return False
        else:
            return True
    else:
        return False
number = int(input("Enter a Number:"))
print(is_prime(number))