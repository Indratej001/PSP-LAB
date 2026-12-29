# Practical 5 - Question 15
# Calculate power using iterative and recursive approaches

def power_iterative(base, exponent):
    result = 1
    for _ in range(abs(exponent)):
        result *= base
    if exponent < 0:
        return 1 / result
    return result

def power_recursive(base, exponent):
    if exponent == 0:
        return 1
    if exponent < 0:
        return 1 / power_recursive(base, -exponent)
    return base * power_recursive(base, exponent - 1)

base = float(input("Enter the base: "))
exponent = int(input("Enter the exponent: "))

if base == 0 and exponent < 0:
    print("Zero cannot be raised to a negative power")
else:
    print("Iterative result:", power_iterative(base, exponent))
    print("Recursive result:", power_recursive(base, exponent))

# Recursion trace for 2^3:
# power(2, 3) = 2 * power(2, 2)
#             = 2 * 2 * power(2, 1)
#             = 2 * 2 * 2 * power(2, 0)
#             = 2 * 2 * 2 * 1 = 8
#
# Comparison:
# Both approaches take O(|exponent|) time.
# Iterative uses O(1) extra space; recursive uses O(|exponent|) stack space.
