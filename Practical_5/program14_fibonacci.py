# Practical 5 - Question 14
# Fibonacci using iterative and recursive approaches

def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_iterative(terms):
    series = []
    first, second = 0, 1
    for _ in range(terms):
        series.append(first)
        first, second = second, first + second
    return series

n = int(input("Enter number of terms: "))
if n < 0:
    print("Enter a non-negative number")
else:
    print("Iterative Fibonacci series:", fibonacci_iterative(n))
    print("Recursive Fibonacci series:",
          [fibonacci_recursive(i) for i in range(n)])

# Recursion trace for fibonacci_recursive(4):
# F(4) = F(3) + F(2)
#      = [F(2) + F(1)] + [F(1) + F(0)]
#      = [(F(1) + F(0)) + 1] + [1 + 0]
#      = 3
#
# Comparison:
# Iterative: O(n) time and O(n) space for the result list.
# Simple recursion: O(2^n) time and O(n) call-stack space.
