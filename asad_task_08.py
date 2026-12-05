# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            : Muhammad Asad
#  GitHub username : (write your GitHub username here)
#  Date            : 6 December 2026
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  This is the LAST task file. After this, the repo should
#  hold task 01 to task 08, a README.md and a .gitignore.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
#   A) git push
#   B) git add task_08.py
#   C) git status
#   D) git commit -m "Add task 08"
#
# Order: check what changed (git status), stage the file (git add),
# save a snapshot (git commit), then send it to GitHub (git push).

ex1_order = "C, B, D, A"

# 1. What does git status say right after git init in a folder with 2 files?
#    It says "No commits yet" and lists the 2 files under "Untracked files",
#    meaning Git can see them but is not tracking them yet.
# 2. You commit but don't push. Is the change on GitHub?
#    No. A commit is saved only on my own computer. git push sends it to GitHub.
# 3. What does the dot mean in git add . ?
#    The dot means "the current folder", so it stages every new and changed
#    file in this folder and its subfolders.

ex1_answer_1 = "It says 'No commits yet' and lists both files as untracked (not added yet)."
ex1_answer_2 = "No. A commit stays on my computer until I run git push."
ex1_answer_3 = "The dot means the current folder, so git add . stages all new and changed files here."


# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
ex2_error_1 = (
    "Git does not know who I am, so it cannot sign the commit. Fix: "
    "git config --global user.name \"Muhammad Asad\" and "
    "git config --global user.email \"me@example.com\", then commit again."
)
ex2_error_2 = (
    "There is no branch called main yet because I have not made any commit "
    "(or my branch is still called master). Fix: make a first commit, then "
    "run git branch -M main and git push -u origin main."
)
ex2_error_3 = (
    "I am not inside a Git repository, because git init was never run in this "
    "folder (or I am in the wrong folder). Fix: cd into the project folder, or "
    "run git init to create the repository."
)
ex2_error_4 = (
    "GitHub has a commit that I do not have on my computer (for example one "
    "made on the website), so my push was rejected. Fix: git pull --rebase "
    "to bring it in first, then git push again."
)


# ------------------------------------------------------------
# Exercise 3: Build your repo (done live in the session)
# ------------------------------------------------------------
#   git init -> git add . -> git commit -m "..." ->
#   git remote add origin <URL> -> git branch -M main ->
#   git push -u origin main

repo_link = "https://github.com/Muhammadasad43/codestart-python"


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# These are the files on my repo page (all pushed with git).

t1_files_in_repo = [
    "asad_task_01.py",
    "asad_task_02.py",
    "asad_task_03.py",
    "asad_task_04.py",
    "asad_task_05.py",
    "asad_task_06.py",
    "asad_task_07.py",
    "asad_task_08.py",
]


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# The first line of my README.md:

t2_readme_title = "# CodeStart Python Foundations"


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# Output of: git log --oneline
# (paste it between the triple quotes after you have made your commits)

t3_git_log = """
89c51ec Update README after clone test
86c99bd Add task 08
4a70322 Add gitignore
ce70543 Add README
4445e46 Add Week 3 tasks (05 and 06)
d2a284a Update date in asad_task_04.py
83e312d Update date in asad_task_03.py
77833b2 Update GitHub username in asad_task_04.py
d78aacb Update GitHub username in asad_task_03.py
015ff8f Add files via upload
b845ffe Add files via upload
"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
# Contents of my .gitignore file:

t4_gitignore = """
__pycache__/
.venv/
*.pyc
.DS_Store
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# The exact commands I used:

t5_commands = """
git clone https://github.com/Muhammadasad43/codestart-python clone-test
cd clone-test
echo "Clone test works." >> README.md
git add README.md
git commit -m "Update README after clone test"
git push
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}
for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")
print("Task files listed:", len(t1_files_in_repo), "of 8")
