a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if b == 0:
    print("Divisor cannot be zero")
else:
    print("Floor division:", a // b)
    print("Modulus:", a % b)
    print("-17 // 5 =", -17 // 5)
    print("-17 % 5 =", -17 % 5)
