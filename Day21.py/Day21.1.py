# For class inheritance
class Animal:
    def __init__(self):
        self.num_eyes = 2
    def breadth(self):
        print("Inhale, exhele")
# Make a super class
class Fish(Animal):
    def __init__(self):
        super().__init__()
    def breadth(self):
        super().__init__()
        print("moving under the water")
    def swim(self):
        print("Moving in water")
nemo = Fish()
nemo.swim()
nemo.breadth()
print(nemo.num_eyes)