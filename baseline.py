
print("HCL GUVI - Programming and Logic Assessment")

student = input("Enter student name: ")
year = int(input("Enter your current study year: "))
problems_solved = int(input("How many coding problems have you solved? "))

print("\n--- Assessment Record ---")
print("Student:", student)
print("Study Year:", year)
print("Problems Solved:", problems_solved)

if problems_solved >= 20:
    print("Baseline Level: Intermediate")
elif problems_solved >= 5:
    print("Baseline Level: Beginner")
else:
    print("Baseline Level: Getting Started")
