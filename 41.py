# Demonstrate different types of errors

# 1. Syntax Error
# print("Hello"  # Missing closing bracket

# 2. Name Error
try:
    print(x)
except NameError as e:
    print("Name Error:", e)

# 3. Type Error
try:
    result = 10 + "Hello"
except TypeError as e:
    print("Type Error:", e)

# 4. Zero Division Error
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Zero Division Error:", e)

# 5. Value Error
try:
    num = int("abc")
except ValueError as e:
    print("Value Error:", e)

# 6. Index Error
try:
    numbers = [10, 20, 30]
    print(numbers[5])
except IndexError as e:
    print("Index Error:", e)

