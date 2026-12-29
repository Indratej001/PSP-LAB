# Practical 3 - Question 2
number = int(input("Enter a number: "))
sign = -1 if number < 0 else 1
temp = abs(number)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print("Reversed number:", reverse * sign)
