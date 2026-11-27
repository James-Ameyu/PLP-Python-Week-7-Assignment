
import csv

try:
    with open("hubs.csv", "r") as f:
        rows = list(csv.DictReader(f))
except FileNotFoundError:
    # Print an error message and use an empty list
    print("hubs.csv not found")
    rows = []

total = 0
passed = 0

for row in rows:
    # Convert score from text to integer
    score = int(row["score"])
    total += score
    if score >= 50:
        # Add 1 to passed
        passed += 1

average = round(total / len(rows), 1) if rows else 0.0

with open("report.txt", "w") as f:
    f.write("LEARNER REPORT\n")
    f.write("Total learners: " + str(len(rows)) + "\n")
    f.write("Passed: " + str(passed) + "\n")
    # Write the failed count
    f.write("Failed: " + str(len(rows) - passed) + "\n")
    f.write("Average score: " + str(average) + "\n")

print("Report written to report.txt")
