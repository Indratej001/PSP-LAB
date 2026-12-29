def simple_interest(principal, rate=5, time=1):
    si = (principal * rate * time) / 100
    return si

p = float(input("Enter principal amount: "))
result = simple_interest(p)
print("Rate of Interest: 5%")
print("Time: 1 year")
print("Simple Interest:", result)
