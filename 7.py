# Dictionary

a = {
    1: "Mahek",
    2: "Jethva",
    "Age": 21
}

# Accessing values
print("Name:", a[1])
print("Surname:", a[2])
print("Age:", a["Age"])

# Dictionary methods
print("Keys:", a.keys())
print("Values:", a.values())
print("Items:", a.items())

# Iteration
print("Dictionary Elements:")
for key, value in a.items():
    print(key, ":", value)
