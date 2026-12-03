# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 06: Functions & Libraries (Session 06)
# ============================================================
#
#  Name            : Muhammad Asad
#  GitHub username : Muhammadasad43
#  Date            : 3 December 2026
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  FILES YOU NEED
#  marks.csv must be in the SAME folder as this file (Task 4).
#  Libraries (once, in the VS Code terminal):
#      pip install pandas openpyxl
# ============================================================

import csv
import math
import os

# Folder of this file, so marks.csv is found wherever you run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction: 8
#
# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction: Hi, then None  (g has no return, so r is None)
#
# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction: 15  (b uses its default value of 10)
#
# 4)  print(round(7.456, 1))
#     My prediction: 7.5
#
# 5)  import math
#     print(math.sqrt(49))
#     My prediction: 7.0  (sqrt always gives a float)
#
# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction: 0 a, then 1 b

print("--- Exercise 1 ---")


def f(x):
    return x * 2


print(f(4))


def g():
    print("Hi")


r = g()
print(r)


def h(a, b=10):
    return a + b


print(h(5))

print(round(7.456, 1))

print(math.sqrt(49))

for i, c in enumerate("ab"):
    print(i, c)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# Original buggy program:
#
#     def average(nums)
#         total = sum(nums)
#         avg = total / len(nums)
#
#     result = average(72, 95)
#     print(f"Average: {result}")
#
#     import maths
#     print(maths.sqrt(16))

print("--- Exercise 2 ---")


def average(nums):              # Bug 1 (SyntaxError): the def line was missing a colon.
    total = sum(nums)
    avg = total / len(nums)
    return avg                  # Bug 2 (wrong answer, no error): there was no return, so the
                                # function gave back None. Return the result.


result = average([72, 95])      # Bug 3 (TypeError): average() takes ONE argument (a list), but
print(f"Average: {result}")     # it was given two numbers. Pass them inside a list.

import math                     # Bug 4 (ModuleNotFoundError): the module is called "math",
print(math.sqrt(16))            # not "maths".


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
print("--- Exercise 3 ---")


def calc_bmi(weight, height):
    """Return the BMI for a weight in kg and a height in metres."""
    return weight / height ** 2


def bmi_category(bmi):
    """Return the BMI category name for a BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

bmi = calc_bmi(weight, height)
print(f"BMI: {round(bmi, 2)} ({bmi_category(bmi)})")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
print("--- Task 1 ---")


def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * r ** 2


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def c_to_f(c):
    """Convert a temperature from Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


print("circle_area(3) ->", round(circle_area(3), 2))
print("circle_area(5) ->", round(circle_area(5), 2))
print("is_even(7)     ->", is_even(7))
print("is_even(10)    ->", is_even(10))
print("c_to_f(37)     ->", round(c_to_f(37), 2))
print("c_to_f(0)      ->", round(c_to_f(0), 2))


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1)  def greet(name, greeting="Hello"):
#         return f"{greeting}, {name}!"
#     print(greet("Sara", "Salam"))
#     My prediction: Salam, Sara!  (the default "Hello" is replaced by "Salam")
#
# 2)  def add(a, b):
#         print(a + b)
#     x = add(2, 3)
#     print(x)
#     My prediction: 5, then None  (add prints but does not return)
#
# 3)  def min_max(nums):
#         return min(nums), max(nums)
#     print(min_max([4, 9, 1]))
#     My prediction: (1, 9)  (returning two values gives a tuple)
#
# 4)  print(divmod(17, 5))
#     My prediction: (3, 2)  (quotient and remainder)
#
# 5)  print(sorted(["kiwi", "fig", "mango"], key=len))
#     My prediction: ['fig', 'kiwi', 'mango']  (sorted by length: 3, 4, 5)
#
# 6)  from math import ceil
#     print(ceil(4.1))
#     My prediction: 5  (ceil rounds UP)

print("--- Task 2 ---")


def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(greet("Sara", "Salam"))


def add(a, b):
    print(a + b)


x = add(2, 3)
print(x)


def min_max(nums):
    return min(nums), max(nums)


print(min_max([4, 9, 1]))

print(divmod(17, 5))

print(sorted(["kiwi", "fig", "mango"], key=len))

from math import ceil
print(ceil(4.1))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# Original buggy program:
#
#     def get_total(nums):
#         total = 0
#         for n in nums:
#             total += n
#     return total
#
#     result = get_total([10, 20, 30])
#     print(total)
#
#     with open("total.txt", "r") as f:
#         f.write(result)

print("--- Task 3 ---")


def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                # Bug 1 (SyntaxError): "return" was not indented, so it sat
                                # outside the function. It must be inside get_total().


result = get_total([10, 20, 30])
print(result)                   # Bug 2 (NameError): total only exists inside the function.
                                # Print the variable that holds the returned value: result.

with open(os.path.join(BASE_DIR, "total.txt"), "w") as f:   # Bug 3 (UnsupportedOperation): "r"
    f.write(str(result))                                    # is read mode, so writing fails.
                                                            # Use "w". Bug 4 (TypeError): write()
                                                            # accepts only strings, so convert
                                                            # the number with str().


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
print("--- Task 4 ---")


def get_grade(marks):
    """Return the grade letter for a mark out of 100."""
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


lines = []
all_marks = []

with open(os.path.join(BASE_DIR, "marks.csv"), newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        student_marks = int(row["marks"])       # CSV values are strings, so convert
        all_marks.append(student_marks)
        lines.append(f"{row['name']}: {student_marks} - {get_grade(student_marks)}")

for line in lines:
    print(line)

with open(os.path.join(BASE_DIR, "report.txt"), "w") as report:
    for line in lines:
        report.write(line + "\n")

class_average = sum(all_marks) / len(all_marks)
print(f"Class average: {class_average}")

# Bonus: check the average with pandas
try:
    import pandas as pd
    df = pd.read_csv(os.path.join(BASE_DIR, "marks.csv"))
    print("Pandas average:", df["marks"].mean())
except ImportError:
    print("pandas is not installed (pip install pandas), skipping the bonus")


# ------------------------------------------------------------
# Task 5: Your field  (Option B: Dilution calculator, C1V1 = C2V2)
# ------------------------------------------------------------
print("--- Task 5 ---")

# Formula: C1 x V1 = C2 x V2, so V1 = (C2 x V2) / C1
# c1 = stock concentration, c2 = wanted concentration,
# v2 = final volume. V1 is the volume of stock to take.


def dilution_volume(c1, c2, v2):
    """Return V1, the volume of stock (concentration c1) needed to make
    a volume v2 at concentration c2."""
    return (c2 * v2) / c1


print("dilution_volume(10, 2, 50)  ->", dilution_volume(10, 2, 50))
print("dilution_volume(100, 5, 20) ->", dilution_volume(100, 5, 20))
print("dilution_volume(1, 0.1, 10) ->", dilution_volume(1, 0.1, 10))
