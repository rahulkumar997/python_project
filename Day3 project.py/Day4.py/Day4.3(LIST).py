# List = It is the collection of items in a particular order.it is a mutable data type. it is allow duplicate values.it is using defined by square brackets[].
# fruits = ["Apple","Banana","Cherry"]
# # print(fruits)
# # Fill the another List with the same value as the first List
# fruits[1] = "Mango"
# print(fruits)
# import random
# import random
# friends = ["Kumar","Rohit","RAhul","Muskan","Monika"]
# # friends = random.randint(0,4)
# # print(friends)
# print(random.choice(friends))
# # Another way to print random name from the list
# random_index = random.randint(a=0 , b=4)
# print(friends[random_index])
# Nested List = it is the list inside the list. it is also called as the 2D list.
fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pears"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]

dirty_dozen = [fruits, vegetables]
# Fruits list is the first list in the dirty dozen list and Vegetable list is the second list in the dirty dozen list.
# in dirty dozen list 1 = vegetables list and 0 = fruits inside the vegetables list 1 = kale
print(dirty_dozen[1][1])