import math

# Ask the user to enter the lengths of the two shorter sides
side_a = int(input("Enter the length of the first side: "))
side_b = int(input("Enter the length of the second side: "))

# Calculate the square of each side
side_a_squared = side_a ** 2
side_b_squared = side_b ** 2

# Add the squared values together
sum_of_squares = side_a_squared + side_b_squared

# Calculate the square root to find the hypotenuse
hypotenuse = math.sqrt(sum_of_squares)

# Display the result
print("The length of the hypotenuse is:", hypotenuse)
