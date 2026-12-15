
def generate_subsets(subjects, max_hours):
    combinations = []

    n = len(subjects)

    for i in range(1 << n):
        total_hours = 0
        total_priority = 0
        selected = []

        for j in range(n):
            if i & (1 << j):
                subject = subjects[j]

                total_hours += subject["hours"]
                total_priority += subject["priority"]
                selected.append(subject)

        if total_hours <= max_hours:
            combinations.append(
                (total_hours, total_priority, selected)
            )

    return combinations


def divide_and_conquer(subjects, max_hours):
    # Divide subjects into two halves
    middle = len(subjects) // 2

    left = subjects[:middle]
    right = subjects[middle:]

    # Generate combinations for both halves
    left_combinations = generate_subsets(left, max_hours)
    right_combinations = generate_subsets(right, max_hours)

    best_priority = 0
    best_hours = 0
    best_subjects = []

    # Combine possible combinations
    for left_hours, left_priority, left_selected in left_combinations:

        remaining_hours = max_hours - left_hours

        for right_hours, right_priority, right_selected in right_combinations:

            if right_hours <= remaining_hours:

                total_priority = left_priority + right_priority

                if total_priority > best_priority:
                    best_priority = total_priority
                    best_hours = left_hours + right_hours

                    best_subjects = (
                        left_selected + right_selected
                    )

    selected_names = [
        subject["subject"] for subject in best_subjects
    ]

    return selected_names, best_hours, best_priority
