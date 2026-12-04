#iterable Example
fruits=["pineapplle","watermelon","grapes"]

print("iterable using for loop:")
for fruit in fruits:
    print(fruit)

#iterator Example

print("\n iterator using iter() and next():")

it=iter(fruits)

print(next(it))
print(next(it))
print(next(it))

