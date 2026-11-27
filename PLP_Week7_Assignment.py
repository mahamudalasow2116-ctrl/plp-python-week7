# PLP WEEK 7 ASSIGNMENT
## My Notes & The Report Builder

**Student Name:** Mahamud Abdi  
**Repository Name:** plp-python-week7

---

# QUESTION 1: MY NOTES

```python
# Write three notes to a new file
with open("my_notes.txt", "w") as f:
    f.write("Python is fun\n")
    f.write("Files are useful\n")
    f.write("Week 7 is going well\n")

# Add a fourth note WITHOUT erasing the first three
with open("my_notes.txt", "a") as f:
    f.write("I added this later\n")

# Read the file back and print each line with no blank lines between
print("--- My notes ---")
with open("my_notes.txt", "r") as f:
    for line in f:
        print(line, end="")

# Count the lines
with open("my_notes.txt", "r") as f:
    lines = f.readlines()

print("Total lines:", len(lines))
```

### Expected output

```text
--- My notes ---
Python is fun
Files are useful
Week 7 is going well
I added this later
Total lines: 4
```

### Generated file: my_notes.txt

```text
Python is fun
Files are useful
Week 7 is going well
I added this later
```

---

# QUESTION 2: THE REPORT BUILDER

## Part 1: hubs.csv

```csv
name,hub,score
Amina,ASAL,82
Brian,NENAP,45
Fatuma,ASAL,90
Kevin,TCDM,61
Halima,NENAP,38
```

## Part 2: report_builder.py

```python
import csv

try:
    with open("hubs.csv", "r") as f:
        rows = list(csv.DictReader(f))
except FileNotFoundError:
    print("hubs.csv not found")
    rows = []

total = 0
passed = 0

for row in rows:
    score = int(row["score"])
    total += score
    if score >= 50:
        passed += 1

average = round(total / len(rows), 1) if rows else 0

with open("report.txt", "w") as f:
    f.write("LEARNER REPORT\n")
    f.write("Total learners: " + str(len(rows)) + "\n")
    f.write("Passed: " + str(passed) + "\n")
    f.write("Failed: " + str(len(rows) - passed) + "\n")
    f.write("Average score: " + str(average) + "\n")

print("Report written to report.txt")
```

## Part 3: Generated report.txt

```text
LEARNER REPORT
Total learners: 5
Passed: 3
Failed: 2
Average score: 63.2
```

---

# README.md

## Week 7 Assignment: My Notes & The Report Builder

### Files Description

- `my_notes.py` - Writes, appends, reads and counts notes.
- `my_notes.txt` - Stores the four notes.
- `report_builder.py` - Reads learner data and generates a report.
- `hubs.csv` - Contains learner names, hubs and scores.
- `report.txt` - Contains the generated learner report.

### What would happen if you changed "a" to "w" in Question 1?

Changing `"a"` to `"w"` would erase the existing contents of the file before writing the new note. The first three notes would be lost, and only the fourth note would remain.

---

# GITHUB SUBMISSION

**Repository name:** `plp-python-week7`

**Visibility:** Public

**Repository link:**

https://github.com/thesonofbillionairemom-netizen/plp-python-week7

**Required repository contents:**

1. my_notes.py
2. my_notes.txt
3. report_builder.py
4. hubs.csv
5. report.txt
6. README.md

**Screenshots required:**
- Screenshot of the notes program running.
- Screenshot of report.txt showing the correct results.

**Final instruction:** Run both programs, confirm the generated files contain the expected results, and add all six required files to the public GitHub repository.
