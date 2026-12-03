# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Muhammad Asad
#  GitHub username : Muhammadasad43
#  Date            : 3 December 2026
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2  (looks up the value of key "b")
#
# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction: 0  ("z" is missing, so get() gives the default 0)
#
# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction: {'x': 9}  (assigning to an existing key updates it)
#
# 4)  print(len({"a": 1, "a": 2}))
#     My prediction: 1  (keys are unique; the second "a" replaces the first)
#
# 5)  print(len({1, 2, 2, 3}))
#     My prediction: 3  (a set removes duplicates)
#
# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction: [1, 2, 3]  (| is union, sorted() returns a list)

print("--- Exercise 1 ---")

d = {"a": 1, "b": 2}
print(d["b"])

d = {"a": 1}
print(d.get("z", 0))

d = {"x": 5}
d["x"] = 9
print(d)

print(len({"a": 1, "a": 2}))

print(len({1, 2, 2, 3}))

print(sorted({1, 2} | {2, 3}))


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# Original buggy program:
#
#     marks = {"Ali": 72, "Sara": 95}
#     print(marks["ali"])
#     marks.append("Omar", 64)
#
#     for name, m in marks:
#         print(name, m)
#
#     seen = {}
#     seen.add(5)

print("--- Exercise 2 ---")

marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])             # Bug 1 (KeyError): keys are case-sensitive, so "ali" does not
                                # exist. The key is "Ali".

marks["Omar"] = 64              # Bug 2 (AttributeError): dictionaries have no append(). Add a
                                # new pair with marks[key] = value.

for name, m in marks.items():   # Bug 3 (ValueError): looping over a dictionary gives only the
    print(name, m)              # keys. Use .items() to get (key, value) pairs.

seen = set()                    # Bug 4 (AttributeError): {} makes an empty DICTIONARY, which has
seen.add(5)                     # no add(). An empty set must be written set().
print(seen)


# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
print("--- Exercise 3 ---")

sentence = input("Sentence: ")
words = sentence.lower().split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1      # get() returns 0 for a new word

for word, n in counts.items():
    print(f"{word}: {n}")

print("Unique words:", len(set(words)))

# Bonus: the most common word
if counts:
    most_common = max(counts, key=counts.get)
    print(f"Most common word: {most_common} ({counts[most_common]})")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
print("--- Task 1 ---")

students = {
    "Ali": 72,
    "Sara": 95,
    "Omar": 64,
    "Hina": 88,
    "Zara": 79,
}

students["Bilal"] = 81          # add a 6th student
students["Omar"] = 70           # update Omar's marks
del students["Hina"]            # delete one student

for name, marks_value in students.items():
    print(f"{name}: {marks_value}")

topper = max(students, key=students.get)
average = sum(students.values()) / len(students)

print(f"Topper: {topper} ({students[topper]})")
print(f"Average: {average}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction: ['a', 'b']
#
# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction: {'a': 1, 'b': 1}  ("b" is missing, so get gives 0, then + 1)
#
# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction: True False  ("in" checks the KEYS, not the values)
#
# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction: 3  (the set is {1, 2, 3}; adding 1 again changes nothing)
#
# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction: [2, 3]  (& is intersection: items in both)
#
# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction: 80  (the list is at "marks", index 1 is the second item)

print("--- Task 2 ---")

d = {"a": 1, "b": 2}
print(list(d.keys()))

d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)

print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})

s = {3, 1, 3, 2}
s.add(1)
print(len(s))

print(sorted({1, 2, 3} & {2, 3, 4}))

student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# Original buggy program:
#
#     fruits = ["apple", "mango", "apple", "kiwi"]
#     count = {}
#     for f in fruits:
#         count[f] = count[f] + 1
#
#     for fruit, n in count.item():
#         print(fruit, n)
#
#     unique = set(fruits)
#     print(unique[0])
#     print(sorted(unique)

print("--- Task 3 ---")

fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1      # Bug 1 (KeyError): count[f] fails the first time a fruit
                                        # appears because the key does not exist yet. Use get()
                                        # with a default of 0.

for fruit, n in count.items():           # Bug 2 (AttributeError): the method is items(), not item().
    print(fruit, n)

unique = set(fruits)
print(sorted(unique)[0])                 # Bug 3 (TypeError): sets have no order, so unique[0] is not
                                         # allowed. Turn it into a sorted list first.
print(sorted(unique))                    # Bug 4 (SyntaxError): the closing bracket ")" was missing.


# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
print("--- Task 4 ---")

phonebook = {}

while True:
    print("1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        number = input("Number: ").strip()
        phonebook[name] = number
        print("Contact saved")
    elif choice == "2":
        name = input("Name: ").strip()
        print(phonebook.get(name, "Not found"))
    elif choice == "3":
        name = input("Name: ").strip()
        if name in phonebook:
            del phonebook[name]
            print("Contact deleted")
        else:
            print("That contact is not in the phone book")
    elif choice == "4":
        if len(phonebook) == 0:
            print("Phone book is empty")
        else:
            for name, number in phonebook.items():
                print(f"{name}: {number}")
    elif choice == "5":
        break
    else:
        print("Please choose 1, 2, 3, 4 or 5")


# ------------------------------------------------------------
# Task 5: Your field  (Option A: Base counter)
# ------------------------------------------------------------
print("--- Task 5 ---")

dna = input("Enter a DNA sequence: ").strip().upper()

base_counts = {"A": 0, "T": 0, "G": 0, "C": 0}
for base in dna:
    if base in base_counts:             # ignore any letter that is not A, T, G or C
        base_counts[base] += 1

print(base_counts)
for base, n in base_counts.items():
    print(f"{base}: {n}")
