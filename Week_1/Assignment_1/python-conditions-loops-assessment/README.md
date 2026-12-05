# Python Conditions and Loops Assessment

## 1. Project Overview
This project contains two Python programs demonstrating conditional statements (`if`, `elif`, `else`) and loops (`for`, `range()`, counters, and accumulators) with input validation.

```text
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

---

## 2. Description of Both Programs

### Task 1: Student Scholarship Eligibility System (`student_scholarship_system.py`)
- Takes student name, marks (%), attendance (%), and monthly family income (Rs.).
- Validates inputs (non-empty name, marks and attendance `0–100`, income `>= 0`).
- Checks eligibility (`marks >= 80%`, `attendance >= 85%`, `income <= Rs. 50,000`).
- Awards **Full Scholarship** (`marks >= 90%`) or **Partial Scholarship** (`marks 80–89%`), or displays exact rejection reason(s).

### Task 2: Smart Pharmacy Inventory and Sales System (`pharmacy_inventory_system.py`)
- Asks how many medicines to process and loops through them using `for` and `range()`.
- Takes medicine name, stock, unit price, and quantity sold (ensuring `quantity_sold <= stock`).
- Calculates sale amount and remaining stock, shows a low-stock warning if remaining stock `< 10`, tracks total revenue and restock count, and prints a final daily report.

---

## 3. Python Concepts Used
- Variables, `input()`, `print()`, f-strings
- Arithmetic & comparison operators (`+`, `-`, `*`, `>=`, `<=`, `<`, `>`)
- Conditional statements (`if`, `elif`, `else`)
- Loops (`for` with `range()`, `while` for validation)
- Counters, accumulators, functions, and `try/except ValueError`

---

## 4. How to Run Both Programs

```bash
cd python-conditions-loops-assessment

# Run Task 1
python student_scholarship_system.py

# Run Task 2
python pharmacy_inventory_system.py
```

---

## 5. Sample Input and Output

### Task 1 Sample
**Input:** `Ayesha Khan`, Marks: `93.5`, Attendance: `91`, Income: `42000`
```text
=======================================================
         SCHOLARSHIP EVALUATION REPORT
=======================================================
Student Name          : Ayesha Khan
Marks Obtained        : 93.50%
Attendance            : 91.00%
Monthly Family Income : Rs. 42,000.00
-------------------------------------------------------
Eligibility Status    : ELIGIBLE
Awarded Tier          : Full Scholarship
Remarks               : Congratulations! You qualify for 100% scholarship coverage.
=======================================================
```

### Task 2 Sample
**Input:** `3` medicines -> `Paracetamol` (`50`, `15.50`, `42`), `Amoxicillin` (`25`, `80`, `10`), `Insulin Pen` (`12`, `1250`, `5`)
```text
=======================================================
         DAILY PHARMACY INVENTORY & SALES REPORT
=======================================================
Total Medicines Processed : 3
Total Daily Revenue       : Rs. 7,701.00
Medicines Needing Restock : 2
Restock Alert List:
  - Paracetamol: 8 unit(s) remaining
  - Insulin Pen: 7 unit(s) remaining
=======================================================
```

---

## 6. Test Cases & Results

| Test Case | Input | Expected Result | Status |
| :--- | :--- | :--- | :--- |
| Full Scholarship | Marks `92`, Att `90`, Income `40000` | Eligible — Full Scholarship | PASS |
| Partial Scholarship | Marks `85`, Att `88`, Income `35000` | Eligible — Partial Scholarship | PASS |
| Ineligible (Multiple Reasons) | Marks `74`, Att `80`, Income `65000` | Not Eligible (3 reasons shown) | PASS |
| Invalid Scholarship Inputs | Empty name, Marks `105`/`abc`, Income `-100` | Re-prompts until valid input | PASS |
| Pharmacy Normal & Low Stock | Stock `50`, Price `15.50`, Sold `42` | Sale `Rs. 651.00`, Rem `8` (Low Stock Warning) | PASS |
| Pharmacy Boundary (`Rem = 10`) | Stock `25`, Price `45.5`, Sold `15` | Sale `Rs. 682.50`, Rem `10` (No Warning) | PASS |
| Pharmacy Oversell Check | Stock `50`, Sold `60` | Error shown, re-prompts for valid quantity | PASS |

---

## 7. Author Details
- **Git UserName:** Sarmad-Rj
- **Email:** sarmadrajpoot291@gmail.com

