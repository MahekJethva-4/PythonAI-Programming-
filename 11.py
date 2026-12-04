# Conditional Statements

marks = int(input("Enter your marks: "))

# if statement
if marks >= 40:
    print("You are eligible for the next class.")
# if-else statement
if marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")

# if-elif-else statement
if marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Grade: D")
