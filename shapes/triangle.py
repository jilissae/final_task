import math
from .shape import Shape


class Triangle(Shape):
    def __init__(self, color, a, b, c):
        super().__init__(color)

        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Sides must be positive")
        if (a + b <= c) or (a + c <= b) or (b + c <= a):
            raise ValueError("Invalid triangle! Sum of two sides must be > third.")
        self._a = a
        self._b = b
        self._c = c

    def get_perimeter(self):
        perimeter = self._a + self._b + self._c
        return perimeter

    def get_area(self):
        pol_perimeter = self.get_perimeter() / 2
        area = math.sqrt(
            pol_perimeter * (pol_perimeter - self._a) * (pol_perimeter - self._b) * (pol_perimeter - self._c))
        return area

    def __str__(self):
        return f"Triangle ({self._color}) | Sides: {self._a}, {self._b}, {self._c}"


