# height = float(input("Enter the Height: "))
# weight = float(input("Enter the Weight: "))
# if height > 3:
#     raise ValueError("Human height should not be greater than 3 meters.")
# bmi = weight / (height ** 2)
# print("The BMI is: ", bmi)
fruits = ["Apple", "Pear", "Orange"]

# Catch the exception and make sure the code runs without crashing.
def make_pie(index):
    fruit = fruits[index]
    print(fruit + " pie")
if make_pie > 2:
    raise ValueError("It is out of the range")
make_pie(4)
