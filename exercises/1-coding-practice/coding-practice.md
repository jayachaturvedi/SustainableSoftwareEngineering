# Exercise 1: Improving Coding Practices

## Introduction

In this exercise, you will explore how good coding practices can make software easier to understand, maintain and reuse.

You will start with a simple Python program that calculates the hypotenuse of a right-angled triangle using Pythagoras' theorem. The program works, but its code could be improved!

Your task is to improve the program by applying four coding practices:

1. **Comments:** Explain what the code does and make it easier for others to understand.
2. **Code organisation:** Organise related instructions into functions.
3. **Naming conventions:** Use meaningful names for variables and functions.
4. **Failing gracefully:** Handle unexpected inputs and errors rather than allowing the program to crash.

## Part 1: Examine the original code

Create a Python file called `pythagoras.py` and copy the following code into it:

```python
import math

var1 = int(input("Enter first number: "))
var2 = int(input("Enter second number: "))

var3 = var1 ** 2
var4 = var2 ** 2

var5 = var3 + var4

var6 = math.sqrt(var5)

print(var6)
```

Run the program and try entering different values.

Consider the following questions:

- Can you easily understand what each variable represents?
- Is it clear what each section of the code does?
- What happens if someone enters text instead of a number?
- What happens if someone enters a negative number?
- Could parts of this program be reused in another application?

## Part 2: Improve the code

Now improve the original program using the four coding practices introduced above.

### Task 1: Naming conventions

Replace the generic variable names (`var1`, `var2`, etc.) with meaningful names that describe the information they store.

For example, what would be a better name for `var1` if it represents the length of one side of the triangle?

### Task 2: Comments

Add comments to explain the different stages of the calculation.

Think about what another developer would need to understand when reading your code.

### Task 3: Code organisation

Organise the calculation into a function called `calculate_hypotenuse()`.

The function should:
- Accept two side lengths as arguments.
- Calculate the hypotenuse.
- Return the result.

Keep the user input and output separate from the calculation itself.

### Task 4: Failing gracefully

Improve the program so that it handles unexpected input.

Consider:
- What happens if the user enters text instead of a number?
- What happens if the user enters a negative number?
- How could you use `try` and `except` to handle errors?

Your program should display a helpful error message rather than crashing unexpectedly.

## Part 3: Test your improved program

Once you have improved your code, try the following inputs:

| First side | Second side | Expected result |
|---|---|---|
| 3 | 4 | 5 |
| 5 | 12 | 13 |
| 6 | 8 | 10 |
| 2.5 | 6 | 6.5 |
| -3 | 4 | Error message |
| hello | 4 | Error message |

Check that your program produces the expected results and handles invalid inputs appropriately.

## Part 4: Reflection

Consider the following questions:

1. How have meaningful variable and function names improved the readability of your code?
2. Why are comments useful when working with other developers?
3. What are the advantages of organising code into functions?
4. Why is it important for software to handle unexpected inputs?
5. How might these practices help make research software more sustainable in the long term?

## Extension challenge

If you finish early, consider the following improvements:

- Add a loop so the user can perform multiple calculations without restarting the program.
- Add validation to ensure that both side lengths are positive numbers.
- Display the result with a clear message, rather than just printing the numerical value.
- Add a docstring to explain what the `calculate_hypotenuse()` function does.

**Remember:** The aim is not just to make the program work. It is to make the program easier for someone else to understand, maintain and build upon.
