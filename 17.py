num = [1, 2, 3, 4, 5]

# List comprehension
square_list = [x**2 for x in num]
print("List Comprehension:", square_list)

# Dictionary comprehension
square_dict = {x: x**2 for x in num}
print("Dictionary Comprehension:", square_dict)

# Set comprehension
square_set = {x**2 for x in num}
print("Set Comprehension:", square_set)

