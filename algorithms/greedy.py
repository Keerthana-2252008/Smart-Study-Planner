
def greedy(subjects, max_hours):

    # Calculate priority per hour
    sorted_subjects = sorted(
        subjects,
        key=lambda subject:
            subject["priority"] / subject["hours"],
        reverse=True
    )

    selected = []
    total_hours = 0
    total_priority = 0

    # Select subjects with the highest ratio first
    for subject in sorted_subjects:

        if total_hours + subject["hours"] <= max_hours:

            selected.append(subject["subject"])
            total_hours += subject["hours"]
            total_priority += subject["priority"]

    return selected, total_hours, total_priority
