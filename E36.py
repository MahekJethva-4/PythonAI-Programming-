# Part 1: MRO
class A:
    pass

class B(A):
    pass

print("MRO of B:", B.__mro__)

# Part 2: Magic Method (__add__)
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

n1 = Number(90)
n2 = Number(54)
print("Sum:", n1 + n2)  # Calls __add__


