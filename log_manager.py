# Log Manager

# Create log entries
print("=== Create Log File ===")
logs = [
  ("INFO", "Application started"),
  ("WARNING", "Low memory detected"),
  ("ERROR", "Failed to connect to database"),
  ("INFO", "User logged in"),
  ("ERROR", "File not found: config.yaml"),
  ("INFO", "Processing complete"),
  ("WARNING", "Slow response time")
]
with open("app.log", "w") as f:
  for level, message in logs:
    f.write(f"[{level}] {message}\n")
print(f"Wrote {len(logs)} log entries")

print()

# Read and display all logs
print("=== All Logs ===")
with open("app.log", "r") as f:
  for line in f:
    print(f"  {line.strip()}")

print()

# Filter error logs
print("=== Error Logs ===")
with open("app.log", "r") as f:
  errors = [line.strip() for line in f if "ERROR" in line]
for error in errors:
  print(f"  {error}")
print(f"Found {len(errors)} errors")

print()

# Count by level
print("=== Log Summary ===")
counts = {}
with open("app.log", "r") as f:
  for line in f:
    level = line.split("]")[0].strip("[")
    counts[level] = counts.get(level, 0) + 1
for level, count in sorted(counts.items()):
  print(f"  {level}: {count}")

print()

# Append new entry
print("=== Append Entry ===")
with open("app.log", "a") as f:
  f.write("[INFO] Backup completed\n")
print("Added new log entry")

# Verify total
with open("app.log", "r") as f:
  total = len(f.readlines())
print(f"Total entries: {total}")
