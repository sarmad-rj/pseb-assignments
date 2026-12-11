# Python Functions, Strings, and Lists Assessment

## Overview
This project contains two beginner-friendly Python programs built to practice core Python fundamentals: functions (`def`, parameters, `return`), string manipulation, input validation, and list operations.

### Project Structure
```text
python-functions-lists-assessment/
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

---

## Description of Both Programs

### 1. Student Result Card Generator (`result_card_generator.py`)
Generates a formatted result card for a single student across 5 subjects (`Mathematics`, `English`, `Science`, `Computer`, `Urdu`).
- Cleans the student's name using `.strip()` and `.title()`.
- Validates that the roll number contains digits only using `.isdigit()`.
- Validates marks for each subject between `0` and `100` (handles non-numeric and out-of-range inputs).
- Calculates total marks, percentage (formatted to 2 decimal places), and grade (`A+`, `A`, `B`, `C`, `D`, or `Fail`).
- Marks the result as `Fail` if any subject score is below `40` or if the overall percentage is below `50%`.
- Prints a neat result card using f-strings.

### 2. Class Marks Analyzer (`class_marks_analyzer.py`)
Collects names and marks for an entire class and produces a class performance summary.
- Asks for the number of students (validates positive integer).
- Stores student names and marks in two separate lists using `.append()`.
- Validates every student's mark between `0` and `100`.
- Calculates class average, highest mark, lowest mark, and identifies the student(s) who scored them.
- Counts how many students passed (`50` or more) and failed (below `50`).
- Lists students who scored above the class average.
- Displays all marks sorted from highest to lowest using `sorted(..., reverse=True)`.

---

## Python Concepts Used
- **Functions:** `def`, parameters, `return` values, single-responsibility helper functions (`format_name`, `get_valid_marks`, `calculate_percentage`, `get_grade`, `get_positive_int`, `calculate_average`, `count_pass_fail`, `get_above_average_students`).
- **Strings & Formatting:** `.strip()`, `.title()`, `.isdigit()`, `.join()`, and f-strings (`:.2f`, `:g`, `:<12`).
- **Lists & Built-in Functions:** creating lists (`[]`), `.append()`, `for` loops, `len()`, `sum()`, `max()`, `min()`, and `sorted()`.
- **Control Flow & Validation:** `while True` loops, `if`/`elif`/`else`, and `try`/`except ValueError` for safe numeric input.

---

## How to Run Both Programs

Make sure Python 3 is installed, open a terminal inside the `python-functions-lists-assessment` folder, and run:

### Run Student Result Card Generator
```bash
python result_card_generator.py
```

### Run Class Marks Analyzer
```bash
python class_marks_analyzer.py
```

---

## Sample Input and Output

### Program 1: `result_card_generator.py`

**Sample Input:**
```text
Enter student name:   ayesha khan  
Enter roll number (digits only): 1042
Enter marks for Mathematics (0-100): 92
Enter marks for English (0-100): 85
Enter marks for Science (0-100): 78
Enter marks for Computer (0-100): 88
Enter marks for Urdu (0-100): 90
```

**Sample Output:**
```text
==========================================
           STUDENT RESULT CARD
==========================================
Name        : Ayesha Khan
Roll Number : 1042
------------------------------------------
Mathematics : 92 / 100
English     : 85 / 100
Science     : 78 / 100
Computer    : 88 / 100
Urdu        : 90 / 100
------------------------------------------
Total Marks : 433 / 500
Percentage  : 86.60%
Grade       : A
Result      : Pass
==========================================
```

### Program 2: `class_marks_analyzer.py`

**Sample Input:**
```text
How many students are in the class? 4
Enter name of student 1: zainab
Enter marks for Zainab (0-100): 88
Enter name of student 2: bilal
Enter marks for Bilal (0-100): 42
Enter name of student 3: hira
Enter marks for Hira (0-100): 95
Enter name of student 4: usman
Enter marks for Usman (0-100): 67
```

**Sample Output:**
```text
=============================================
            CLASS MARKS ANALYSIS
=============================================
Total Students : 4
Class Average  : 73.00
Highest Marks  : 95 (Scored by: Hira)
Lowest Marks   : 42 (Scored by: Bilal)
Passed (50+)   : 3
Failed (<50)   : 1

Students Above Class Average:
- Zainab
- Hira

Marks Sorted (Highest to Lowest):
- 95
- 88
- 67
- 42
=============================================
```

---

## Unit Cases & Test Cases with Test Results

### Unit Cases (Function-Level Verification)

| ID | Function | Input | Expected Output | Actual Output | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U1 | `format_name(name)` | `"  ayesha khan  "` | `"Ayesha Khan"` | `"Ayesha Khan"` | Pass |
| U2 | `format_name(name)` | `"ALI RAZA"` | `"Ali Raza"` | `"Ali Raza"` | Pass |
| U3 | `calculate_percentage(total, max_total)` | `(433, 500)` | `86.6` | `86.6` | Pass |
| U4 | `calculate_percentage(total, max_total)` | `(500, 500)` | `100.0` | `100.0` | Pass |
| U5 | `get_grade(percentage)` | `90` | `"A+"` | `"A+"` | Pass |
| U6 | `get_grade(percentage)` | `86.6` | `"A"` | `"A"` | Pass |
| U7 | `get_grade(percentage)` | `75` | `"B"` | `"B"` | Pass |
| U8 | `get_grade(percentage)` | `60` | `"C"` | `"C"` | Pass |
| U9 | `get_grade(percentage)` | `55` | `"D"` | `"D"` | Pass |
| U10 | `get_grade(percentage)` | `49.5` | `"Fail"` | `"Fail"` | Pass |
| U11 | `calculate_average(marks_list)` | `[88, 42, 95, 67]` | `73.0` | `73.0` | Pass |
| U12 | `count_pass_fail(marks_list)` | `[88, 42, 95, 67]` | `(3, 1)` | `(3, 1)` | Pass |
| U13 | `get_above_average_students(names, marks, avg)` | `(['Zainab','Bilal','Hira','Usman'], [88,42,95,67], 73.0)` | `['Zainab', 'Hira']` | `['Zainab', 'Hira']` | Pass |
| U14 | `get_above_average_students(names, marks, avg)` | `(['Ali','Sara'], [70,70], 70.0)` | `[]` | `[]` | Pass |

### Program Test Cases (End-to-End Execution)

| ID | Program | Scenario & Input | Expected Behavior | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T1 | `result_card_generator.py` | Valid student (`"  ayesha khan  "`, roll `"1042"`, marks `92, 85, 78, 88, 90`) | Formats name to `Ayesha Khan`, total `433 / 500`, `86.60%`, Grade `A`, Result `Pass` | Matched expected output (exit code 0) | Pass |
| T2 | `result_card_generator.py` | Invalid roll `"20a5"` then `"2015"`, invalid marks `105`, `-5`, `"abc"`, then `95, 90, 88, 92, 35` | Re-prompts on invalid roll/marks; overall `80.00%` (Grade `A`) but Result `Fail` because Urdu is `35` (< 40) | Re-prompted properly and printed Result `Fail` (exit code 0) | Pass |
| T3 | `result_card_generator.py` | Overall percentage below 50 (`"sana tariq"`, roll `"309"`, marks `45, 48, 40, 42, 49`) | Total `224 / 500`, `44.80%`, Grade `Fail`, Result `Fail` | Matched expected output (exit code 0) | Pass |
| T4 | `result_card_generator.py` | Empty name `"   "` then `"noor fatima"`, roll `"1"`, marks `100, 100, 100, 100, 100` | Rejects empty name; total `500 / 500`, `100.00%`, Grade `A+`, Result `Pass` | Re-prompted on empty name and matched expected output (exit code 0) | Pass |
| T5 | `result_card_generator.py` | Boundary pass with decimal marks (`"fahad mir"`, roll `"505"`, marks `50, 40, 60, 50.5, 50`) | Total `250.5 / 500`, `50.10%`, Grade `D`, Result `Pass` | Matched expected output (exit code 0) | Pass |
| T6 | `class_marks_analyzer.py` | Invalid count (`0`, `"abc"`), invalid marks (`105`, `-3`, `"abc"`), 4 students (`Zainab 88`, `Bilal 42`, `Hira 95`, `Usman 67`) | Re-prompts on invalid values; Avg `73.00`, High `95 (Hira)`, Low `42 (Bilal)`, Pass `3`, Fail `1`, Above `[Zainab, Hira]`, Sorted `95, 88, 67, 42` | Matched expected output (exit code 0) | Pass |
| T7 | `class_marks_analyzer.py` | Tie for highest marks (`3` students: `Ali 75`, `Sara 75`, `Omar 50`) | Avg `66.67`, Highest `75 (Ali, Sara)`, Lowest `50 (Omar)`, Pass `3`, Fail `0`, Above `[Ali, Sara]` | Matched expected output (exit code 0) | Pass |
| T8 | `class_marks_analyzer.py` | Single-student class (`1` student: `mariam 91`) | Avg `91.00`, Highest `91 (Mariam)`, Lowest `91 (Mariam)`, Pass `1`, Fail `0`, Above avg `None` | Matched expected output (exit code 0) | Pass |
| T9 | `class_marks_analyzer.py` | All students equal marks (`3` students: `Ahmed 60`, `Saad 60`, `Taha 60`) | Avg `60.00`, High `60 (Ahmed, Saad, Taha)`, Low `60 (Ahmed, Saad, Taha)`, Pass `3`, Fail `0`, Above avg `None` | Matched expected output (exit code 0) | Pass |
| T10 | `class_marks_analyzer.py` | Empty name `"  "` then `"dua"` (`35`), `"zoya"` (`49.5`), all failed | Re-prompts on empty name; Avg `42.25`, High `49.5 (Zoya)`, Low `35 (Dua)`, Pass `0`, Fail `2`, Above `[Zoya]`, Sorted `49.5, 35` | Re-prompted on empty name and matched expected output (exit code 0) | Pass |

---

## Author Details
- **Git Username:** `Sarmad-Rj`
- **Email:** `sarmadrajpoot291@gmail.com`
