def cal_grade(marks):
    if marks<90:
        return"A+"
    elif marks<80:
        return"A"
    elif marks<60:
        return"B"
    elif marks<50:
        return"C"
    else:
        return"Fail"


NAME=str(input("Enter the Name of student:"))

MARKS=float(input("Enter the student marks:"))

GRADE=cal_grade(MARKS)

print("student information")
print("Name:",NAME)
print("Marks:",MARKS)
print("Grade:",GRADE)
