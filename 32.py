#Constructors
class Employee:
    def __init__(self,name,num):
        self.num=num
        self.name=name

    def display(self):
        print(self.num,self.name)

emp1=Employee("MahekJ",89)
emp2=Employee("Monika",100)

emp1.display()

emp2.display()

#Destructors
class Student:
    def __init__(self,name):
        self.name=name
        print("Constructor called")

    def __del__(self):
        print("Destructor called for",self.name)

s=Student("MahekJ")

del s
