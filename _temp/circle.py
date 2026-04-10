import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius **2

    def circumference(self):
        return 2 * math.pi * self.radius

    @classmethod
    def from_diameter(cls, diameter):
        return cls(radius = diameter / 2)

circle = Circle(5)
print("area:", circle.area())
print("circumference:", f"{circle.circumference():,.2f}")

circle2 = Circle.from_diameter(100)
print("area:", circle2.area())



