# # Block scope in Python refers to the visibility and accessibility of variables within a specific
# block of code, such as within a function or a conditional statement. In the provided code snippet,
# the variable `new_enemy` is defined within the `create_enemy()` function block. This means that
# `new_enemy` is only accessible within the `create_enemy()` function and cannot be accessed outside
# of it. This demonstrates the concept of block scope in Python, where variables defined within a
# block are limited to that block and its nested blocks.
# game_level = 3
# # Create a collection of enemies
# enemies = ["Skeleton", "Zombie", "Alien"]
# def create_enemy():
#     if game_level < 5:
#         new_enemy = enemies[0]
#         print(new_enemy)

# create_enemy()
i = 50
def foo():
    i = 100
    return i

foo()
print(i)