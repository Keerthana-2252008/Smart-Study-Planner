from flask import Flask, render_template, request, jsonify
import time
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from algorithms.brute_force import brute_force
from algorithms.divide_conquer import divide_and_conquer
from algorithms.dynammic_programming import dynamic_programming
from algorithms.greedy import greedy

app = Flask(__name__)

ALGORITHMS = [
    ("Brute Force", brute_force),
    ("Divide and Conquer", divide_and_conquer),
    ("Dynamic Programming", dynamic_programming),
    ("Greedy", greedy),
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/plan", methods=["POST"])
def plan():
    data = request.get_json(silent=True) or {}
    subjects = data.get("subjects", [])
    max_hours = data.get("max_hours")

    if not isinstance(max_hours, int) or isinstance(max_hours, bool) or not 1 <= max_hours <= 100:
        return jsonify({"error": "Available hours must be a whole number from 1 to 100."}), 400
    if not isinstance(subjects, list) or not subjects:
        return jsonify({"error": "Please add at least one subject."}), 400
    if len(subjects) > 20:
        return jsonify({"error": "Please use 20 subjects or fewer so Brute Force remains practical."}), 400

    cleaned = []
    names_seen = set()
    for item in subjects:
        if not isinstance(item, dict):
            return jsonify({"error": "Invalid subject information."}), 400
        name = str(item.get("subject", "")).strip()
        hours = item.get("hours")
        priority = item.get("priority")
        if not name or len(name) > 60:
            return jsonify({"error": "Each subject needs a name (maximum 60 characters)."}), 400
        if name.lower() in names_seen:
            return jsonify({"error": f'"{name}" is listed more than once. Please use unique subject names.'}), 400
        if not isinstance(hours, int) or isinstance(hours, bool) or not 1 <= hours <= 100:
            return jsonify({"error": f'Hours for "{name}" must be a whole number from 1 to 100.'}), 400
        if not isinstance(priority, int) or isinstance(priority, bool) or not 1 <= priority <= 100:
            return jsonify({"error": f'Priority for "{name}" must be a whole number from 1 to 100.'}), 400
        names_seen.add(name.lower())
        cleaned.append({"subject": name, "hours": hours, "priority": priority})

    results = []
    for name, algorithm in ALGORITHMS:
        start = time.perf_counter()
        selected, hours, priority = algorithm(cleaned, max_hours)
        elapsed = (time.perf_counter() - start) * 1000
        results.append({
            "name": name,
            "selected": selected,
            "hours": hours,
            "priority": priority,
            "time_ms": round(elapsed, 6)
        })

    return jsonify({
        "max_hours": max_hours,
        "subject_count": len(cleaned),
        "best_priority": max(r["priority"] for r in results),
        "results": results
    })
import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)