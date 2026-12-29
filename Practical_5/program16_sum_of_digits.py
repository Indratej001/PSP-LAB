# Practical 5 - Question 16
# Sum of digits using iterative and recursive approaches

def sum_digits_iterative(number):
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total

def sum_digits_recursive(number):
    number = abs(number)
    if number == 0:
        return 0
    return (number % 10) + sum_digits_recursive(number // 10)

number = int(input("Enter a number: "))
print("Iterative sum of digits:", sum_digits_iterative(number))
print("Recursive sum of digits:", sum_digits_recursive(number))

# Recursion trace for 123:
# sum(123) = 3 + sum(12)
#           = 3 + 2 + sum(1)
#           = 3 + 2 + 1 + sum(0)
#           = 3 + 2 + 1 + 0 = 6
#
# Comparison:
# Both approaches take O(d) time, where d is the number of digits.
# Iterative uses O(1) extra space; recursive uses O(d) stack space.
