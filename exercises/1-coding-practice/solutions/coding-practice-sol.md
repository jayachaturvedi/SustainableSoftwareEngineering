# Exercise 1: Solutions – Improving Coding Practices

This document provides one possible solution to Exercise 1. There are several ways to improve the original program, and your solution does not need to look exactly like this one.

The important thing is to apply good coding practices to make the software easier to understand, maintain and reuse.

## 1. Improved Pythagoras calculator

```python
import math

def calculate_hypotenuse(side_a, side_b):
    """
    Calculate the hypotenuse of a right-angled triangle.

    Args:
        side_a: Length of the first shorter side.
        side_b: Length of the second shorter side.

    Returns:
        The length of the hypotenuse.
    """
    if side_a <= 0 or side_b <= 0:
        raise ValueError("Side lengths must be positive numbers.")

    # Calculate the square of each side
    side_a_squared = side_a ** 2
    side_b_squared = side_b ** 2

    # Add the squared values together
    sum_of_squares = side_a_squared + side_b_squared

    # Calculate the square root to find the hypotenuse
    hypotenuse = math.sqrt(sum_of_squares)

    return hypotenuse


# Ask the user to enter the lengths of the two shorter sides
try:
    side_a = float(input("Enter the length of the first side: "))
    side_b = float(input("Enter the length of the second side: "))

    # Calculate the hypotenuse
    result = calculate_hypotenuse(side_a, side_b)

    # Display the result
    print("The length of the hypotenuse is:", result)

except ValueError as error:
    print("Invalid input:", error)
```

## 2. How does this solution apply good coding practices?

### A. Comments and documentation

Comments explain what different sections of the code do.

For example:

```python
# Calculate the square of each side
side_a_squared = side_a ** 2
side_b_squared = side_b ** 2
```

The function also contains a docstring, which describes its purpose, inputs and output.

Comments and documentation help other developers understand the code without having to work everything out themselves.

### B. Code organisation

The calculation has been moved into a separate function:

```python
def calculate_hypotenuse(side_a, side_b):
```

This separates the mathematical calculation from the user interaction.

The function can now be reused by other parts of the program or even imported into another Python application.

For example:

```python
result = calculate_hypotenuse(3, 4)
print(result)
```

This would return `5.0` without asking the user to enter anything.

### C. Naming conventions

The original program used generic variable names such as:

```python
var1 = int(input("Enter first number: "))
var2 = int(input("Enter second number: "))
```

The improved version uses descriptive names:

```python
side_a = float(input("Enter the length of the first side: "))
side_b = float(input("Enter the length of the second side: "))
```

Meaningful names make the code easier to read and understand.

### D. Failing gracefully

The improved program uses `try` and `except` to handle unexpected input.

```python
try:
    side_a = float(input("Enter the length of the first side: "))
    side_b = float(input("Enter the length of the second side: "))

except ValueError:
    print("Invalid input. Please enter a number.")
```

If the user enters text such as `hello`, Python cannot convert it into a number using `float()`. It raises a `ValueError`, which is caught by the `except` block.

The program can then display a helpful error message instead of producing an uncontrolled error.

We also check that side lengths are positive:

```python
if side_a <= 0 or side_b <= 0:
    raise ValueError("Side lengths must be positive numbers.")
```

This prevents invalid side lengths from being used in the calculation.

## 3. Example outputs

**Valid input:**

```text
Enter the length of the first side: 3
Enter the length of the second side: 4
The length of the hypotenuse is: 5.0
```

**Decimal input:**

```text
Enter the length of the first side: 2.5
Enter the length of the second side: 6
The length of the hypotenuse is: 6.5
```

**Text input:**

```text
Enter the length of the first side: hello
Invalid input: could not convert string to float: 'hello'
```

**Negative input:**

```text
Enter the length of the first side: -3
Enter the length of the second side: 4
Invalid input: Side lengths must be positive numbers.
```

## 4. Reflection

**1. How have meaningful variable and function names improved the readability of your code?**

They make it easier to understand what information is being stored and what each function does. This reduces the need to interpret the code line by line.

**2. Why are comments useful when working with other developers?**

Comments provide additional explanations about the purpose of code and help other developers understand how it works. This is particularly useful when maintaining or extending software written by someone else.

**3. What are the advantages of organising code into functions?**

Functions group related instructions together, reduce repetition and allow code to be reused. They also make programs easier to test, debug and maintain.

**4. Why is it important for software to handle unexpected inputs?**

Users do not always provide the input that a program expects. Handling unexpected inputs prevents avoidable crashes and provides helpful feedback, making software more reliable.

**5. How might these practices help make research software more sustainable in the long term?**

Research software may need to be maintained, updated or reused by different researchers over many years. Clear, organised and well-documented code makes it easier for others to understand, verify, modify and build upon the original work.

## 5. Key takeaway

Good coding practices are not just about making code look neat. They help make software:

- **Understandable:** Other people can read and follow the code.
- **Maintainable:** Changes and bug fixes are easier to make.
- **Reusable:** Functions and components can be used in other projects.
- **Reliable:** Unexpected inputs and errors are handled appropriately.

These qualities contribute to the long-term sustainability of research software.

---

*Note: This is one possible solution, not the only correct answer. Your implementation may differ while still demonstrating the same good coding practices.*
