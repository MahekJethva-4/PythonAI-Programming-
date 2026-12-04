import os
import sys

# Create a directory
os.mkdir("MyFolder")
print("Directory created")

# Display files
print(os.listdir())

# Create a file
f = open("test.txt", "w")
f.write("Hello Python")
f.close()
print("File created")

# Rename file
os.rename("test.txt", "new.txt")
print("File renamed")

# Delete file
os.remove("new.txt")
print("File deleted")

# Current directory
print(os.getcwd())

# Exit program
sys.exit()

