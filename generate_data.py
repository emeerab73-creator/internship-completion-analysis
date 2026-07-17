"""
generate_data.py
Generates a realistic synthetic dataset simulating internship enrollment,
completion, and dropout records across departments, durations, and mentor
interaction levels. Internee.pk did not supply a dataset for this task,
so this script builds one that mirrors real-world internship program patterns.
"""

import numpy as np
import pandas as pd

np.random.seed(42)

N = 400

departments = [
    "Data Analytics", "Digital Marketing", "Web Development",
    "Graphic Design", "Content Writing", "UI/UX Design",
    "Virtual Assistance", "HR"
]

# Departments have slightly different baseline completion tendencies
dept_base_completion = {
    "Data Analytics": 0.72, "Digital Marketing": 0.68, "Web Development": 0.63,
    "Graphic Design": 0.70, "Content Writing": 0.75, "UI/UX Design": 0.66,
    "Virtual Assistance": 0.60, "HR": 0.71
}

durations = [4, 6, 8, 12]  # weeks

rows = []
start_pool = pd.date_range("2025-06-01", "2026-05-01", freq="W")

for i in range(1, N + 1):
    dept = np.random.choice(departments)
    duration = int(np.random.choice(durations, p=[0.35, 0.30, 0.25, 0.10]))
    mentor_sessions = int(np.clip(np.random.poisson(4), 0, 12))  # # of mentor check-ins
    enroll_date = np.random.choice(start_pool)

    # Base completion probability shaped by department, duration, mentor interaction
    base = dept_base_completion[dept]
    duration_effect = {4: 0.05, 6: 0.02, 8: -0.03, 12: -0.10}[duration]
    mentor_effect = (mentor_sessions - 4) * 0.035  # more mentor contact -> higher completion odds

    prob_complete = np.clip(base + duration_effect + mentor_effect, 0.05, 0.97)
    roll = np.random.rand()

    if roll < prob_complete:
        status = "Completed"
    elif roll < prob_complete + (1 - prob_complete) * 0.65:
        status = "Dropped"
    else:
        status = "In Progress"

    rows.append({
        "intern_id": f"INT{i:04d}",
        "department": dept,
        "enrollment_date": pd.Timestamp(enroll_date).date().isoformat(),
        "duration_weeks": duration,
        "mentor_sessions": mentor_sessions,
        "status": status
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/internship_analysis/data/internship_data.csv", index=False)
print(df.head(10).to_string(index=False))
print("\nShape:", df.shape)
print("\nStatus counts:\n", df["status"].value_counts())
