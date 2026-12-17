import math

# Pythagoras follows the theorem
# a^2 + b^2 = c^2
# where c is the hypotenuse 

def compute_hypotenuse(a, b):
    a_squared = a*a
    b_squared = b*b
    c = math.sqrt(a_squared + b_squared)
    return c

def get_integer(user_message):
    while True: # Not sure if this is meant to be here, lemme come back to this
        try: 
            inp = int(input(user_message))
            return inp
        except ValueError:
            print("Oops!  That was no valid number.  Try again...")

a = get_integer("Enter first number: ")
b = get_integer("Enter second number: ")

# applying Pythagoras to compute the hypotense 
hyp = compute_hypotenuse(a, b)

print(hyp)

area = (a * b) / 2
print("Area of the triangle is: ", area)