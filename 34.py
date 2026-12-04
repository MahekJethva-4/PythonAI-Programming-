class School:
    def school_name(self):
        print("NEW ERA SCHOOL")

class Student(School):
    def student_name(self):
        print("Student Name: MAHEK")

s = Student()

s.school_name()
s.student_name()