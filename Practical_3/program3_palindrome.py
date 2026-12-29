# Practical 3 - Question 3
number = int(input("Enter a number: "))
temp = number
reverse = 0

if number < 0:
    print("Not a palindrome")
else:
    while temp > 0:
        reverse = reverse * 10 + temp % 10
        temp //= 10

    if number == reverse:
        print("Palindrome number")
    else:
        print("Not a palindrome")
