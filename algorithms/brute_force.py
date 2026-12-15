
def brute_force(subjects, max_hours):
    n = len(subjects)

    best_priority = 0
    best_hours = 0
    best_subjects = []

    # Check every possible combination
    for i in range(1 << n):

        total_hours = 0
        total_priority = 0
        selected_subjects = []

        # Check which subjects are selected
        for j in range(n):
            if i & (1 << j):
                subject = subjects[j]

                total_hours += subject["hours"]
                total_priority += subject["priority"]
                selected_subjects.append(subject["subject"])

        # Check whether this combination is better
        if total_hours <= max_hours and total_priority > best_priority:
            best_priority = total_priority
            best_hours = total_hours
            best_subjects = selected_subjects

    return best_subjects, best_hours, best_priority
