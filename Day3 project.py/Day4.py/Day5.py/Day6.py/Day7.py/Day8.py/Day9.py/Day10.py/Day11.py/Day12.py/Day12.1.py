'''
/ _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
/ /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ' _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_|        '''


# Local scope in python
# def my_function():
#     x = 10
#     print(x)
# my_function()
# enemies = 1
# def increse_enemies():
#     global enemies
#     enemies += 1
#     print(f"enemies inside function: {enemies}")
# increse_enemies()
# Global scope in python
player_health = 10
# create a function inside the function
def game():
    def drink_position():
        """
        The function `drink_position` in Python sets the variable `position_strength` to 2 and then prints
        its value.
        """
        position_strength = 2
        print(position_strength)

    drink_position()
game()
print(player_health)
