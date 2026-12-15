
import csv
from algorithms.dynammic_programming import dynamic_programming

subjects = []

with open("data/subjects.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        subjects.append({
            "subject": row["subject"],
            "hours": int(row["hours"]),
            "priority": int(row["priority"])
        })

max_hours = 10

selected, total_hours, total_priority = dynamic_programming(
    subjects, max_hours
)

print("SMART STUDY PLANNER - DYNAMIC PROGRAMMING")
print("------------------------------------------")

print("Selected Subjects:")

for subject in selected:
    print("-", subject)

print("Total Study Hours:", total_hours)
print("Total Priority:", total_priority)
