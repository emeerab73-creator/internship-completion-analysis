# Internship Program Analysis

**Task:** Internee.pk – Data Analytics Internship, Task 1
**Author:** Meerab Ejaz
**Objective:** Analyze and visualize internship completion rates to identify key success factors.

## 📌 Overview
This project analyzes internship enrollment, completion, and dropout data across
8 departments to uncover what drives interns to successfully finish their programs.
Three factors were examined: **department**, **program duration**, and **mentor
interaction level**.

> Note: Internee.pk did not provide a dataset for this task, so a realistic
> synthetic dataset (400 records) was generated to simulate real-world internship
> patterns for this analysis.

## 🗂️ Repository Structure
```
├── data/
│   └── internship_data.csv       # Raw dataset (400 intern records)
├── visuals/
│   ├── completion_by_department.png
│   ├── completion_by_duration.png
│   ├── completion_by_mentor.png
│   └── status_breakdown.png
├── generate_data.py              # Script that builds the dataset
├── analyze.py                    # Analysis + chart generation script
└── README.md
```

## 🔍 Methodology
1. **Data Collection** – Simulated enrollment, completion, and dropout records
   with fields: department, enrollment date, duration (weeks), mentor sessions,
   and final status (Completed / Dropped / In Progress).
2. **Trend Analysis** – Used Python (pandas) to calculate completion rates
   grouped by department, duration, and mentor interaction level.
3. **Visualization** – Used matplotlib to chart the findings.

## 📊 Key Findings

| Factor | Highest Completion | Lowest Completion |
|---|---|---|
| Department | Web Development (85%) | Graphic Design (61%) |
| Duration | 12 weeks (83%) | 8 weeks (68%) |
| Mentor Interaction | High: 6+ sessions (82%) | Low: 0–2 sessions (67%) |

**Overall completion rate:** 75.9% (of interns who finished their program)

### Insights
- **Mentor interaction has a clear, consistent effect** — interns with 6+ mentor
  check-ins completed at a ~15-point higher rate than those with 0–2 sessions.
  This suggests structured mentor touchpoints meaningfully improve retention.
- **Longer isn't always better** — 8-week programs had the lowest completion
  rate, while 12-week programs (likely more structured/committed cohorts) had
  the highest. Duration alone isn't the driver; program structure matters more.
- **Completion varies notably by department**, with technical/creative
  self-paced tracks (Graphic Design, Virtual Assistance) showing more dropout
  than collaborative or deadline-driven tracks (Web Development, Marketing).

### Recommendation
Programs with lower completion rates could benefit from increasing structured
mentor check-ins, since mentor interaction showed the strongest and most
consistent relationship with completion across the dataset.

## 🛠️ Tools Used
- Python, pandas, NumPy, matplotlib

## ▶️ How to Reproduce
```bash
pip install pandas numpy matplotlib
python generate_data.py   # builds data/internship_data.csv
python analyze.py         # prints stats + saves charts to /visuals
```
