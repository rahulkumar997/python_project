import turtle as t
import random
tim = t.Turtle()
colours = ["lime green", "lime green", "blue", "firebrick", "peru", "dark olive green", "moccasin"]
# create a function for num_sides
def draw_shape(num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        tim.forward(100)
        tim.right(angle)
for shape_side_n in range(3, 11):
    tim.color(random.choice(colours))
    draw_shape(shape_side_n)