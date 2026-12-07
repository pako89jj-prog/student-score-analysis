#student-score-analysis

import pandas as pd

data = {
    "student": ["Alice", "Bob", "Charlie", "Diana", "Eve",
                "Frank", "Grace", "Henry", "Iris", "Jack"],
    "course":   ["Python", "Python", "SQL", "SQL", "Python",
                 "SQL", "Python", "SQL", "Python", "SQL"],
    "score":    [92, 78, 85, 91, 88, 72, 95, 68, 84, 90],
    "hours_studied":    [20, 12, 18, 22, 15, 8, 25, 10, 16, 19],
    "passed":   [True, True, True, True, True, False, True, False, True, True],
}
df = pd.DataFrame(data)

print("=" * 50)
print("Raw Data")
print("=" * 50)
print(df.to_string(index=False))

# ---- Q1: Students in Each Course ----
# value_counts() counts occureneces of each unique value in a series.
print("=" * 50)
print("Q1 - Students per course (value_counts)")
print("=" * 50)
print(df["course"].value_counts().to_string())

# ---- Q2 - Average score per course ----
# groupby() splits the DataFrame by the 'course' column.
print("=" * 50)
print("Q2 - Average score per course")
print("=" * 50)
avg_score = df.groupby("course")["score"].mean().round(1)
print(avg_score.to_string())

# ---- Q3 - Top 3 students by score ----
# sort_values() sorts rows
print("=" * 50)
print("Q3 - Top 3 students by score (nlargest)")
print("=" * 50)
top3 = df.nlargest(3, "score")[["student", "course", "score"]]
print(top3.to_string(index=False))

# ---- Q4 - Average hours studied: passed vs no passed ----
#Boolena column 'passed' works perfectly as gropedby key.
print("=" * 50)
print("Q4 - Avg hours studied by pass/fail (groupby on boolean)")
print("=" * 50)
avg_hours = df.groupby("passed")["hours_studied"].mean().round(1)
avg_hours.index = avg_hours.index.map({True: "Passed", False: "Failed"})
print(avg_hours.to_string())

# ---- Q5 - Add 'grade' column ----
#pd.cut() bins continuous values into discrete intervals
print("=" * 50)
print("Q5 - Add 'grade' column(pd.cut for grade bands)")
print("=" * 50)
df["grade"] = pd.cut(
    df["score"],
    bins=[0, 70, 80, 90, 101],
    labels=["F", "C", "B", "A"],
    right=False,
)
print(df[["student", "score", "grade"]].to_string(index=False))

# ----Q6 - Grade distrubution per course ----
# Combine groupby with value_counts to see the grade brakedown per course
print("=" * 50)
print("Q6 - Grade distribution per course (groupby + value_counts + unstack)")
print("=" * 50)
grade_dist = (
    df.groupby("course")["grade"]
    .value_counts()
    .unstack(fill_value=0)
    [["A", "B", "C", "F"]]
)
print(grade_dist.to_string())