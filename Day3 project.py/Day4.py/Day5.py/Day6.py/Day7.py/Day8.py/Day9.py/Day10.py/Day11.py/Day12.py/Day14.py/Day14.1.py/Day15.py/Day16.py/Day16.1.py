# Class Employee:
# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.salary = salary

#     def display(self):
#         print(f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}")
# The `turtle` module in Python is used for creating graphics and shapes by controlling a turtle
# on the screen. In the provided code snippet, a turtle named `timmy` is created using the
# `Turtle()` class from the `turtle` module. The turtle's shape is set to "turtle" using the
# `shape()` method. The turtle object `timmy` is then printed to the console.
from turtle import Turtle, screen
timmy = Turtle()
timmy.shape("turtle")
timmy.color("blue")
timmy.forward(100)
timmy.left(100)
timmy.right(100)
print(timmy)
my_screen = screen()
print(my_screen)
my_screen.exitonclick()
