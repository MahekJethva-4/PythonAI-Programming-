#instance
class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def show(self):
        print('Name:',self.name,'Age:',self.age)

i_var=Student("Mahek",21)
i_var.show()



#class
class Student:
    school_name='KrishnaSchools'

    def __init__(self,name,roll_no):
        self.name=name
        self.roll_no=roll_no

s1=Student("Mahek",89)
print(s1.name, s1.roll_no, Student.school_name)

s2=Student("Priya",90)
print(s2.name, s2.roll_no, Student.school_name)

