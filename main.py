
import csv
import time

from algorithms.brute_force import brute_force
from algorithms.divide_conquer import divide_and_conquer
from algorithms.dynammic_programming import dynamic_programming
from algorithms.greedy import greedy


# Load subject data
subjects = []

with open("data/subjects.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        subjects.append({
            "subject": row["subject"],
            "hours": int(row["hours"]),
            "priority": int(row["priority"])
        })


MAX_HOURS = 10

algorithms = [
    ("Brute Force", brute_force),
    ("Divide and Conquer", divide_and_conquer),
    ("Dynamic Programming", dynamic_programming),
    ("Greedy", greedy)
]


print("=" * 65)
print("              SMART STUDY PLANNER")
print("=" * 65)

print("Available Study Hours:", MAX_HOURS)
print("Number of Subjects:", len(subjects))

print("\nSUBJECT DETAILS")
print("-" * 65)

for subject in subjects:
    print(
        subject["subject"],
        "| Hours:", subject["hours"],
        "| Priority:", subject["priority"]
    )


print("\nALGORITHM RESULTS")
print("=" * 65)

results = []

for name, algorithm in algorithms:

    start_time = time.perf_counter()

    selected, hours, priority = algorithm(
        subjects, MAX_HOURS
    )

    end_time = time.perf_counter()

    execution_time = (end_time - start_time) * 1000

    results.append(
        (name, hours, priority, execution_time)
    )

    print("\nAlgorithm:", name)
    print("Selected Subjects:", ", ".join(selected))
    print("Total Hours:", hours)
    print("Total Priority:", priority)
    print("Execution Time: {:.6f} ms".format(execution_time))


print("\n\nFINAL COMPARISON")
print("=" * 75)

print(
    "{:<25} {:<15} {:<15} {:<15}".format(
        "Algorithm", "Hours", "Priority", "Time (ms)"
    )
)

print("-" * 75)

for name, hours, priority, execution_time in results:
    print(
        "{:<25} {:<15} {:<15} {:<15.6f}".format(
            name, hours, priority, execution_time
        )
    )

print("=" * 75)
