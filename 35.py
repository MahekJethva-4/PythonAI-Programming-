# Single Inheritance

class School:
    def school_name(self):
        print("NEW ERA SCHOOL")

class Student(School):
    def student_name(self):
        print("Student Name: MAHEK")

s = Student()
s.school_name()
s.student_name()

print("==============================")

# Multilevel Inheritance

class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def coding(self):
        print("Developer is writing code")

class Manager(Developer):
    def manage(self):
        print("Manager is managing the team")

m = Manager()
m.work()
m.coding()
m.manage()

print("==============================")

# Multiple Inheritance

class Camera:
    def take_photo(self):
        print("Taking a photo")

class Phone:
    def make_call(self):
        print("Making a phone call")

class Smartphone(Camera, Phone):
    def internet(self):
        print("Browsing the internet")

s = Smartphone()
s.take_photo()
s.make_call()
s.internet()