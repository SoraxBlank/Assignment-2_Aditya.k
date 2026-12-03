n = int(input("Enter a two-digit number: "))
if 10 <= abs(n) <= 99:
    m = abs(n)
    print("Sum of digits =", m // 10 + m % 10)
else:
    print("Not a two-digit number")
