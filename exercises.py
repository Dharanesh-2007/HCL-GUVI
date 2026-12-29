
print("HCL GUVI - Conditional and Loop Exercises")

# Exercise 1: Electricity Bill
print("\n--- Exercise 1: Electricity Bill ---")
units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = 100 * 1.5 + (units - 100) * 2.5
else:
    bill = 100 * 1.5 + 100 * 2.5 + (units - 200) * 4

print("Electricity Bill:", round(bill, 2))

# Exercise 2: Grade Calculator
print("\n--- Exercise 2: Grade Calculator ---")
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")

# Exercise 3: Reverse a Number
print("\n--- Exercise 3: Reverse a Number ---")
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed Number:", reverse)

# Exercise 4: Count Digits
print("\n--- Exercise 4: Count Digits ---")
num = abs(int(input("Enter a number: ")))
count = 0

if num == 0:
    count = 1
else:
    while num > 0:
        count += 1
        num //= 10

print("Number of Digits:", count)

# Exercise 5: Fibonacci Series
print("\n--- Exercise 5: Fibonacci Series ---")
n = int(input("Enter number of terms: "))

a = 0
b = 1

if n <= 0:
    print("Enter a positive number")
else:
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()