from abc import ABC, abstractmethod

# Abstraction: Blueprint class
class Car(ABC):
    @abstractmethod
    def drive(self):
        pass

# Encapsulation: Private data (__speed)
class SportsCar(Car):
    def __init__(self):
        self.__speed = 100  # Private variable

    def drive(self):
        print(f"Driving at {self.__speed} km/h")

my_car = SportsCar()
my_car.drive()
