
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import csv
import sys
import os
import time

# Import algorithms from parent folder
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from algorithms.brute_force import brute_force
from algorithms.divide_conquer import divide_and_conquer
from algorithms.dynammic_programming import dynamic_programming
from algorithms.greedy import greedy


# Page configuration
st.set_page_config(
    page_title="Smart Study Planner",
    page_icon="📚",
    layout="wide"
)

st.title("📚 SMART STUDY PLANNER")
st.subheader("DAA Algorithm Visualization Dashboard")

st.write(
    "Compare Brute Force, Divide and Conquer, "
    "Dynamic Programming and Greedy algorithms."
)

# Load data
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "data", "subjects.csv")

subjects = []

with open(CSV_PATH, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        subjects.append({
            "subject": row["subject"],
            "hours": int(row["hours"]),
            "priority": int(row["priority"])
        })

# Sidebar
st.sidebar.header("Planner Settings")

max_hours = st.sidebar.slider(
    "Available Study Hours",
    min_value=1,
    max_value=20,
    value=10
)

# Run algorithms
algorithms = {
    "Brute Force": brute_force,
    "Divide and Conquer": divide_and_conquer,
    "Dynamic Programming": dynamic_programming,
    "Greedy": greedy
}

results = {}

for name, algorithm in algorithms.items():

    start = time.perf_counter()

    selected, hours, priority = algorithm(
        subjects, max_hours
    )

    end = time.perf_counter()

    results[name] = {
        "selected": selected,
        "hours": hours,
        "priority": priority,
        "time": (end - start) * 1000
    }


# Section 1: Summary
st.header("1. Overall Performance")

optimal_priority = max(
    result["priority"] for result in results.values()
)

col1, col2, col3 = st.columns(3)

col1.metric("Available Study Hours", max_hours)

col2.metric("Number of Subjects", len(subjects))

col3.metric("Best Priority", optimal_priority)


# Section 2: Subject data
st.header("2. Subject Information")

df = pd.DataFrame(subjects)

st.dataframe(df, use_container_width=True)

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["subject"], df["hours"])

ax.set_title("Study Hours Required Per Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Study Hours")

plt.xticks(rotation=40, ha="right")
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)


# Section 3: Subject priorities
fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(
    df["subject"],
    df["priority"]
)

ax.set_title("Priority of Each Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Priority")

plt.xticks(rotation=40, ha="right")
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)


# Section 4: Algorithm comparison
st.header("3. Algorithm Performance Comparison")

comparison = pd.DataFrame([
    {
        "Algorithm": name,
        "Study Hours": result["hours"],
        "Total Priority": result["priority"],
        "Execution Time (ms)": result["time"]
    }
    for name, result in results.items()
])

st.dataframe(
    comparison.style.format({
        "Execution Time (ms)": "{:.6f}"
    }),
    use_container_width=True
)


# Section 5: Priority chart
st.subheader("Priority Comparison")

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    comparison["Algorithm"],
    comparison["Total Priority"]
)

ax.set_ylabel("Total Priority")
ax.set_title("Priority Achieved by Each Algorithm")

plt.xticks(rotation=20)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)


# Section 6: Execution time
st.subheader("Execution Time Comparison")

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    comparison["Algorithm"],
    comparison["Execution Time (ms)"]
)

ax.set_ylabel("Execution Time (milliseconds)")
ax.set_title("Execution Time of Algorithms")

plt.xticks(rotation=20)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)


# Section 7: Selected subjects
st.header("4. Selected Subjects by Algorithm")

for name, result in results.items():

    with st.expander(name, expanded=True):

        st.write("Selected Subjects:")

        for subject in result["selected"]:
            st.write("✅", subject)

        st.write("Total Study Hours:", result["hours"])

        st.write("Total Priority:", result["priority"])


# Section 8: Complexity
st.header("5. Time and Space Complexity")

complexity = pd.DataFrame([
    ["Brute Force", "O(n × 2ⁿ)", "O(n)"],
    ["Divide and Conquer", "O(2ⁿ/² × log(2ⁿ/²))", "O(2ⁿ/²)"],
    ["Dynamic Programming", "O(n × W)", "O(n × W)"],
    ["Greedy", "O(n log n)", "O(n)"]
], columns=[
    "Algorithm", "Time Complexity", "Space Complexity"
])

st.table(complexity)


# Section 9: Conclusion
st.header("6. Project Conclusion")

st.success(
    f"The highest priority achieved is {optimal_priority} "
    f"within the available {max_hours} study hours."
)

st.write(
    "Brute Force, Divide and Conquer and Dynamic Programming "
    "can find the optimal solution for this 0/1 Knapsack problem. "
    "Greedy is faster in this experiment but does not guarantee "
    "the optimal solution."
)

st.info(
    "Execution times depend on the computer and input size. "
    "Use scalability testing to compare how the algorithms "
    "perform as the number of subjects increases."
)
