
import math


class PythagorasCalculator:

    def __init__(self, side_a, side_b):
        self.side_a = side_a
        self.side_b = side_b

    def calculate_hypotenuse(self):
        return math.sqrt(self.side_a**2 + self.side_b**2)


# Main program
try:
    side_a = float(input("Enter first side: "))
    side_b = float(input("Enter second side: "))

    if side_a <= 0 or side_b <= 0:
        raise ValueError("Side lengths must be positive")

    calculator = PythagorasCalculator(side_a, side_b)

    print(f"Hypotenuse: {calculator.calculate_hypotenuse():.2f}")

except ValueError as error:
    print(f"Invalid input: {error}")
