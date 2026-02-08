# File Operations

from pathlib import Path

# Write structured data
print("=== Write Data File ===")
students = [
  ("Alice", 85),
  ("Bob", 92),
  ("Charlie", 78),
  ("Diana", 95)
]
with open("scores.txt", "w") as f:
  f.write("name,score\n")
  for name, score in students:
    f.write(f"{name},{score}\n")
print("Wrote student scores to scores.txt")

print()

# Read line by line
print("=== Read Line by Line ===")
with open("scores.txt", "r") as f:
  for i, line in enumerate(f):
    print(f"  Line {i}: {line.strip()}")

print()

# Process file into dictionary
print("=== Process into Dict ===")
grades = {}
with open("scores.txt", "r") as f:
  next(f)
  for line in f:
    name, score = line.strip().split(",")
    grades[name] = int(score)
print(f"Grades: {grades}")
average = sum(grades.values()) / len(grades)
print(f"Average: {average:.1f}")

print()

# Check file with pathlib
print("=== File Info (pathlib) ===")
path = Path("scores.txt")
print(f"Exists: {path.exists()}")
print(f"Size: {path.stat().st_size} bytes")
print(f"Name: {path.name}")

print()

# Read with pathlib
print("=== Pathlib Read ===")
content = Path("scores.txt").read_text()
lines = content.strip().split("\n")
print(f"Total lines: {len(lines)}")
print(f"First: {lines[0]}")
print(f"Last:  {lines[-1]}")
