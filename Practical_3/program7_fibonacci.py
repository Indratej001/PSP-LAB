# Practical 3 - Question 7
n = int(input("Enter number of terms: "))

if n <= 0:
    print("Please enter a positive number of terms")
else:
    first, second = 0, 1
    print("Fibonacci series:")
    for _ in range(n):
        print(first, end=" ")
        first, second = second, first + second
    print()
