#File 1 :mymodule.py
def greet(name):
 return f"Hello, {name}!"

def add(a, b):
 return a + b

#File 2 : main.py
import mymodule

message = mymodule.greet("MahekJ")
result = mymodule.add(54, 45)

print(message)
print("Sum:", result)
