# Practical 3 - Question 6
a = abs(int(input("Enter first number: ")))
b = abs(int(input("Enter second number: ")))

x, y = a, b
while y != 0:
    x, y = y, x % y

print("GCD:", x)
