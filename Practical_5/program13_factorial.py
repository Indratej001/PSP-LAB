# Practical 5 - Question 13
# Factorial using iterative and recursive approaches

def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Iterative factorial:", factorial_iterative(n))
    print("Recursive factorial:", factorial_recursive(n))

# Recursion trace for n = 4:
# factorial(4) = 4 * factorial(3)
#              = 4 * 3 * factorial(2)
#              = 4 * 3 * 2 * factorial(1)
#              = 4 * 3 * 2 * 1 = 24
#
# Comparison:
# Iterative: O(n) time and O(1) extra space.
# Recursive: O(n) time and O(n) call-stack space.
