import math

# Calculate the hypotenuse
def calculate_hypotenuse(side_a, side_b):
    return math.sqrt(side_a**2 + side_b**2)


# Get user input and handle invalid values
def get_side_length(prompt):
    try:
        side = float(input(prompt))

        if side <= 0:
            raise ValueError("Side length must be positive")

        return side

    except ValueError as error:
        print(f"Invalid input: {error}")
        return None


# Main program: ask for inputs and calculate
side_a = get_side_length("Enter first side: ")
side_b = get_side_length("Enter second side: ")

if side_a is not None and side_b is not None:
    hypotenuse = calculate_hypotenuse(side_a, side_b)
    print(f"Hypotenuse: {hypotenuse:.2f}")

# testing git 