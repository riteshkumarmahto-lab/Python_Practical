# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                  # save charts without opening a window
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- Data: 24 students x 5 subjects ----------
rng = np.random.default_rng(42)
ability = rng.normal(63, 16, size=(24, 1))                      # each student's overall level
marks = np.clip((ability + rng.normal(0, 8, size=(24, 5))).round(), 20, 100).astype(int)
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])
df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 65 else "C" if p >= 50 else "D" if p >= 40 else "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "students_data.csv"), index=False)

averages = df[SUBJECTS].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna().astype(int)
print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)

# ---------- (a) Bar chart ----------
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black", label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_subject_averages.png"), dpi=300)
plt.close(fig)

# ---------- (b) Pie chart ----------
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.12 if v == grade_counts.max() else 0 for v in grade_counts]   # explode top slice
wedges, _, _ = ax.pie(grade_counts.values, labels=grade_counts.index, explode=explode,
                      autopct="%1.1f%%", startangle=90, shadow=True,
                      colors=["#55A868", "#4C72B0", "#CCB974", "#DD8452", "#C44E52"][:len(grade_counts)])
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades", loc="lower right")
ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_grade_distribution.png"), dpi=300)
plt.close(fig)

# ---------- (c) Histogram ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", alpha=0.85,
        label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "hist_percentage.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentage.png")
