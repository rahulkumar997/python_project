# class User:
#     def __init__(self,id, username):
#         self.user_id = id
#         self.username = username
#user_1 = User("011", "Rahul")
#         print(user_1.id)
#         print(user_1.username)
        
class User:
    def __init__(self, user_id, username, follower):
        self.user_id = user_id
        self.username = username
        # Follower set as default value 
        self.follower = follower

# Create object OUTSIDE the class
user_1 = User("011", "Rahul", 0)
user_2 = User("122", "Rohit", 0)
print(user_1.user_id)
print(user_1.username)
print(user_1.follower)
print(user_2.user_id)
print(user_2.username)
print(user_2.follower)
# print(user_1.user_id)
# print(user_1.username)

# print(user_2. id)
# print(user_2. username)
# # print(user_1.follower)
# # print(user_2.follower)
