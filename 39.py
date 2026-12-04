# 1. Write mode ('w') - creates or overwrites
with open("test.txt", "w") as f:
    f.write("Hello World!\n")

# 2. Append mode ('a') - adds new text at the end
with open("test.txt", "a") as f:
    f.write("Learning Python.\n")

# 3. Read mode ('r') - reads the whole file
with open("test.txt", "r") as f:
    print(f.read())
