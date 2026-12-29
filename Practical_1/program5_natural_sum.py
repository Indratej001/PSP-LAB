n = int(input("Enter a positive integer: "))

if n < 1:
    print("Please enter a positive integer.")
else:
    total = 0
    for i in range(1, n + 1):
        total = total + i
    print("Sum of first", n, "natural numbers =", total)
