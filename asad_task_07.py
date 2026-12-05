# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Muhammad Asad
#  GitHub username : Muhammadasad43
#  Date            : 6 December 2026
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  FILES YOU NEED
#  students.csv must be in the SAME folder as this file.
#  Libraries (once, in the VS Code terminal):
#      pip install numpy pandas openpyxl
# ============================================================

import os

import numpy as np
import pandas as pd

# Folder of this file, so students.csv is found wherever you run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENTS_CSV = os.path.join(BASE_DIR, "students.csv")


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction: [2 4 6]  (NumPy multiplies every element)
#
# 2)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3]  (a normal list is repeated)
#
# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction: 6.0  ((4 + 8 + 6) / 3)
#
# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction: [12  8]  (a mask keeps only the values above 6)
#
# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction: (6, 5)  (6 students, 5 columns)
#
# 6)  print(df["python"].max())
#     My prediction: 95  (the highest Python mark)

print("--- Exercise 1 ---")

print(np.array([1, 2, 3]) * 2)

print([1, 2, 3] * 2)

a = np.array([4, 8, 6])
print(a.mean())

a = np.array([5, 12, 8])
print(a[a > 6])

df = pd.read_csv(STUDENTS_CSV)
print(df.shape)

print(df["python"].max())


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# Original buggy program (from the task sheet):
#
#     df = pd.read_csv("students.csv")
#     print(df.head)
#
#     print(df["Python"].mean())
#
#     top = df[df["python"] >= 80 and df["group"] == "B"]
#     ranked = df.sort_values("python", ascending=false)

print("--- Exercise 2 ---")

df = pd.read_csv(STUDENTS_CSV)
print(df.head())                # Bug 1 (no error, strange output): head is a METHOD, so
                                # df.head only printed the method object. Add () to call it.

print(df["python"].mean())      # Bug 2 (KeyError): column names are case-sensitive. The column
                                # is "python", not "Python".

top = df[(df["python"] >= 80) & (df["group"] == "B")]   # Bug 3 (ValueError): "and" cannot compare
                                # whole columns. Use & and put each condition in brackets.

ranked = df.sort_values("python", ascending=False)      # Bug 4 (NameError): the Python value is
print(top)                                              # False with a capital F, not false.
print(ranked)

# The slide version "Fix four lines" had these bugs (same ideas):
#   df.head          -> df.head()              (a method needs brackets)
#   df.shape()       -> df.shape               (shape is an attribute, no brackets: TypeError)
#   df["Python"]     -> df["python"]           (wrong capital letter: KeyError)
#   df["name", "biology"] -> df[["name", "biology"]]  (several columns need a LIST inside the
#                                                      square brackets: KeyError)
print(df[["name", "biology"]])


# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
print("--- Exercise 3 ---")

df = pd.read_csv(STUDENTS_CSV)

print("Average attendance:", round(df["attendance"].mean(), 2))

low = df[df["attendance"] < 80]
print(low[["name", "attendance"]])

df["passed"] = df["python"] >= 50

results_path = os.path.join(BASE_DIR, "results.csv")
df.to_csv(results_path, index=False)
print("Saved results.csv")

# Bonus: average attendance of each group
print(df.groupby("group")["attendance"].mean())


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
print("--- Task 1 ---")

marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])

print("Mean:", marks.mean(), "  Max:", marks.max(), "  Min:", marks.min())
print("Above mean:", marks[marks > marks.mean()])
print("80 or more:", (marks >= 80).sum())     # True counts as 1, so sum() counts them
print("With bonus:", marks + 5)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction: [11 22 33]  (added element by element)
#
# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction: [4 2]  (only the even numbers)
#
# 3)  print(np.arange(1, 6))
#     My prediction: [1 2 3 4 5]  (stop is not included)
#
# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction: (3, 2)  (3 rows, 2 columns)
#
# 5)  print(df["y"].sum())
#     My prediction: 15  (4 + 5 + 6)
#
# 6)  print(len(df[df["x"] > 1]))
#     My prediction: 2  (the rows where x is 2 and 3)

print("--- Task 2 ---")

print(np.array([10, 20, 30]) + np.array([1, 2, 3]))

a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])

print(np.arange(1, 6))

df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(df.shape)

print(df["y"].sum())

print(len(df[df["x"] > 1]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# Original buggy program:
#
#     df = pd.read_csv("students.csv")
#     print(df.shape())
#
#     avg = df["python"].mean
#     print("Average:", avg)
#
#     good = df[df["attendance"] > 80 & df["python"] > 60]
#     good.to_csv("good.csv", index=false)

print("--- Task 3 ---")

df = pd.read_csv(STUDENTS_CSV)
print(df.shape)                 # Bug 1 (TypeError): shape is an attribute, not a method, so it
                                # takes no brackets.

avg = df["python"].mean()       # Bug 2 (no error, strange output): without () the method is not
print("Average:", avg)          # called, so it printed the method object instead of a number.

good = df[(df["attendance"] > 80) & (df["python"] > 60)]   # Bug 3 (ValueError): & binds tighter
                                # than >, so each condition needs its own brackets.

good.to_csv(os.path.join(BASE_DIR, "good.csv"), index=False)   # Bug 4 (NameError): it is False
                                # with a capital F.
print(good)


# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
print("--- Task 4 ---")


def get_grade(marks):
    """Return the grade letter for a mark out of 100 (from Task 06)."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


df = pd.read_csv(STUDENTS_CSV)

# 1. Rows and columns, and the first 3 rows
print(df.shape)
print(df.head(3))

# 2. The topper in python
topper = df.loc[df["python"].idxmax()]
print("Topper:", topper["name"], topper["python"])

# 3. Average python and biology
print("Python average:", round(df["python"].mean(), 2))
print("Biology average:", round(df["biology"].mean(), 2))

# 4. Missing values in each column
print(df.isnull().sum())

# 5. Average python mark of each group
print("Group averages:")
print(df.groupby("group")["python"].mean().round(1))

# 6. Grade column made with get_grade() and apply()
df["grade"] = df["python"].apply(get_grade)
print(df[["name", "python", "grade"]])

# 7. Sort by python (highest first) and save to Excel
ranked = df.sort_values("python", ascending=False)
ranked.to_excel(os.path.join(BASE_DIR, "class_report.xlsx"), index=False)
print("Saved class_report.xlsx")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# My dataset: lab readings of 8 water samples from two sites
# (sample, site, temperature in C, pH).
print("--- Task 5 ---")

lab = pd.DataFrame({
    "sample": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"],
    "site": ["River", "River", "River", "River", "Lake", "Lake", "Lake", "Lake"],
    "temperature": [18.5, 19.2, 20.1, 18.9, 22.4, 23.1, 21.8, 22.9],
    "ph": [7.2, 7.4, 6.9, 7.1, 8.1, 7.9, 8.3, 8.0],
})

# Step 1: first rows and summary statistics (count, mean, min, max...)
print(lab.head())
print(lab.describe())

# Step 2: filter rows with one condition (only the acidic-leaning samples, pH below 7.3)
low_ph = lab[lab["ph"] < 7.3]
print(low_ph)

# Step 3: sort by one column (warmest samples first)
warmest = lab.sort_values("temperature", ascending=False)
print(warmest)

# Step 4: groupby the category column (average temperature and pH of each site)
print(lab.groupby("site")[["temperature", "ph"]].mean().round(2))

# Step 5: save the result to a CSV file
lab.to_csv(os.path.join(BASE_DIR, "lab_results.csv"), index=False)
print("Saved lab_results.csv")
