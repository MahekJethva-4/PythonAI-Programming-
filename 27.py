import shutil
import os

# Setup initial source file
with open("source.txt", "w") as f:
    f.write("This is sample text for file management.")

# 1. Copy file
shutil.copy("source.txt", "copied.txt")
print("File copied to 'copied.txt'.")

# 2. Move / Rename file
shutil.move("copied.txt", "moved.txt")
print("File moved/renamed to 'moved.txt'.")

# 3. Clean up files
for fname in ["source.txt", "moved.txt"]:
    if os.path.exists(fname):
        os.remove(fname)
print("Temporary files cleaned up.")




