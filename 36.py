# Method Overriding and Polymorphism

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Cat(Animal):
    def sound(self):
        print("Cat says MEOW")

class Kitten(Animal):
    def sound(self):
        print("Kitten says MEOW MEOW")

# Creating objects
a = Animal()
c = Cat()
k = Kitten()

# Method Overriding
a.sound()
c.sound()
k.sound()

print("==============================")

# Polymorphism
animals = [Animal(), Cat(), Kitten()]

for x in animals:
    x.sound()