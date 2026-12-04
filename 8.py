my_string = "Hello"
print(id(my_string))
print(my_string)

# Attempting modification creates a new string object
my_string = my_string + " World"
print(id(my_string))
print(my_string)
