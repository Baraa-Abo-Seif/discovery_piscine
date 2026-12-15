#!/usr/bin/env python3
a = int(input("Enter the first number:\n"))
b = int(input("Enter the second number:\n"))
res = a * b
print(f"{a} x {b} = {res}")
if res > 0:
    print("The result is positive.")
elif res < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
