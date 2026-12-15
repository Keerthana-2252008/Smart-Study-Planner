
def dynamic_programming(subjects, max_hours):
    n = len(subjects)

    # Create DP table
    dp = [[0 for _ in range(max_hours + 1)]
          for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):
        hours = subjects[i - 1]["hours"]
        priority = subjects[i - 1]["priority"]

        for w in range(max_hours + 1):

            # Do not select the subject
            dp[i][w] = dp[i - 1][w]

            # Select the subject if it fits
            if hours <= w:
                dp[i][w] = max(
                    dp[i][w],
                    priority + dp[i - 1][w - hours]
                )

    # Find selected subjects
    selected = []
    remaining = max_hours

    for i in range(n, 0, -1):
        if dp[i][remaining] != dp[i - 1][remaining]:
            subject = subjects[i - 1]
            selected.append(subject["subject"])
            remaining -= subject["hours"]

    selected.reverse()

    total_hours = sum(
        subject["hours"]
        for subject in subjects
        if subject["subject"] in selected
    )

    total_priority = dp[n][max_hours]

    return selected, total_hours, total_priority
