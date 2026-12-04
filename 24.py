import random

# Generate a float between 0.0 and 1.0
print("Random float (0.0 to 1.0):", random.random())

# Generate an integer between 1 and 100
print("Random integer (1 to 100):", random.randint(1, 100))

# Random choice from a list
colors = ["red", "blue", "green", "yellow", "purple"]
print("Random choice from list:", random.choice(colors))

# Shuffle a list in-place
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Shuffled list:", numbers)
# Sample multiple unique elements
print("Random sample (3 items):", random.sample(range(1, 50), 3))


