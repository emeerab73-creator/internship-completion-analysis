"""
analyze.py
Analyzes internship completion rates and identifies key success factors:
department, program duration, and mentor interaction level.
Outputs printed summary stats + saved chart images in /visuals.
"""

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.dpi"] = 110
df = pd.read_csv("/home/claude/internship_analysis/data/internship_data.csv")

# Only consider finished outcomes (Completed/Dropped) for completion-rate math;
# "In Progress" interns haven't concluded yet.
finished = df[df["status"].isin(["Completed", "Dropped"])].copy()
finished["completed"] = (finished["status"] == "Completed").astype(int)

overall_rate = finished["completed"].mean()
print(f"Overall completion rate (of finished interns): {overall_rate:.1%}\n")

# --- 1. By Department ---
dept_rate = finished.groupby("department")["completed"].mean().sort_values(ascending=False)
print("Completion rate by department:\n", (dept_rate * 100).round(1), "\n")

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(dept_rate.index[::-1], (dept_rate.values[::-1] * 100), color="#2E7D32")
ax.set_xlabel("Completion Rate (%)")
ax.set_title("Internship Completion Rate by Department")
ax.bar_label(bars, fmt="%.0f%%", padding=3)
ax.set_xlim(0, 100)
plt.tight_layout()
plt.savefig("/home/claude/internship_analysis/visuals/completion_by_department.png")
plt.close()

# --- 2. By Duration ---
duration_rate = finished.groupby("duration_weeks")["completed"].mean().sort_index()
print("Completion rate by duration (weeks):\n", (duration_rate * 100).round(1), "\n")

fig, ax = plt.subplots(figsize=(6, 4.5))
bars = ax.bar(duration_rate.index.astype(str) + "w", duration_rate.values * 100, color="#1565C0")
ax.set_ylabel("Completion Rate (%)")
ax.set_title("Internship Completion Rate by Program Duration")
ax.bar_label(bars, fmt="%.0f%%", padding=3)
ax.set_ylim(0, 100)
plt.tight_layout()
plt.savefig("/home/claude/internship_analysis/visuals/completion_by_duration.png")
plt.close()

# --- 3. By Mentor Interaction level ---
def bucket_mentor(sessions):
    if sessions <= 2:
        return "Low (0-2 sessions)"
    elif sessions <= 5:
        return "Medium (3-5 sessions)"
    else:
        return "High (6+ sessions)"

finished["mentor_level"] = finished["mentor_sessions"].apply(bucket_mentor)
order = ["Low (0-2 sessions)", "Medium (3-5 sessions)", "High (6+ sessions)"]
mentor_rate = finished.groupby("mentor_level")["completed"].mean().reindex(order)
print("Completion rate by mentor interaction level:\n", (mentor_rate * 100).round(1), "\n")

fig, ax = plt.subplots(figsize=(6.5, 4.5))
bars = ax.bar(mentor_rate.index, mentor_rate.values * 100, color="#E65100")
ax.set_ylabel("Completion Rate (%)")
ax.set_title("Internship Completion Rate by Mentor Interaction Level")
ax.bar_label(bars, fmt="%.0f%%", padding=3)
ax.set_ylim(0, 100)
plt.xticks(rotation=10)
plt.tight_layout()
plt.savefig("/home/claude/internship_analysis/visuals/completion_by_mentor.png")
plt.close()

# --- 4. Overall status breakdown (all interns, incl. In Progress) ---
status_counts = df["status"].value_counts()
fig, ax = plt.subplots(figsize=(5.5, 5.5))
colors = {"Completed": "#2E7D32", "Dropped": "#C62828", "In Progress": "#F9A825"}
ax.pie(status_counts.values, labels=status_counts.index, autopct="%1.0f%%",
       colors=[colors[s] for s in status_counts.index], startangle=90)
ax.set_title("Overall Internship Status Breakdown (n=400)")
plt.tight_layout()
plt.savefig("/home/claude/internship_analysis/visuals/status_breakdown.png")
plt.close()

print("All charts saved to /visuals")
