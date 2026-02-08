# File Basics

# Write to a file
print("=== Write to File ===")
with open("hello.txt", "w") as f:
  f.write("Hello, World!\n")
  f.write("Python is awesome!\n")
  f.write("File handling is easy!\n")
print("Wrote 3 lines to hello.txt")

print()

# Read entire file
print("=== Read Entire File ===")
with open("hello.txt", "r") as f:
  content = f.read()
print(content)

print()

# Read as list of lines
print("=== Read Lines as List ===")
with open("hello.txt", "r") as f:
  lines = f.readlines()
print(f"Lines: {lines}")
print(f"Count: {len(lines)}")

print()

# Append to file
print("=== Append to File ===")
with open("hello.txt", "a") as f:
  f.write("New line added!\n")
  f.write("Another line!\n")
print("Appended 2 lines")

print()

# Read after append
print("=== After Append ===")
with open("hello.txt", "r") as f:
  for line in f:
    print(f"  {line.strip()}")
