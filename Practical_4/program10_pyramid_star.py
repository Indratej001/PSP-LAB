# Practical 4 - Question 10
rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    for space in range(rows - i):
        print(" ", end="")
    for star in range(2 * i - 1):
        print("*", end="")
    print()
