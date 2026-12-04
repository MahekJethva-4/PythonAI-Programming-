# Create a sample file
with open("data.txt", "w") as f:
    f.write("ABCDEFGHIJ")

# Using tell() and seek()
with open("data.txt", "r") as f:
    print("Start position:", f.tell())  # 0

    print("Read 3 characters:", f.read(3))  # ABC
    print("Current position:", f.tell())    # 3

    f.seek(0)  # Move pointer back to start
    print("Position after seek(0):", f.tell())  # 0
    print("Read 2 characters:", f.read(2))      # AB


