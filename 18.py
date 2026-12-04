# Variable Scope

total = 0   # Global variable

def calculate(a, b):
    local_total = a + b   # Local variable
    print("Local variable:", local_total)
    print("Global variable:", total)

calculate(10, 20)


def outer():
    x = 10   # Variable in outer function

    def inner():
        nonlocal x
        x = x + 5
        print("Nonlocal variable inside inner:", x)

    inner()
    print("Nonlocal variable in outer:", x)
outer()

