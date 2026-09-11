# Creating own class
class User:
    pass # The pass keyword in Python is basically a “do nothing” placeholder. It tells Python: 
#"I know something should be here, but I don’t want to write it yet.”
# These are without using the __init__ method, which is a constructor method that is called when an object is created from a class.
user_1 = User()
user_1.id = "001"
user_1.username = "Rahul"
print(user_1.username)
user_2 = User()
user_2.id = "002"
user_2.username = "Rohit"
print(user_2.username)