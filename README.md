# Python Conditions and Loops Assessment

## Project Overview
This project contains two separate command-line Python programs prepared for the **Conditions and Loops** assessment. The programs demonstrate input validation, conditional decisions, loops, counters, accumulators, and formatted reports.

## Programs

### 1. `student_scholarship_system.py`
Collects a student's name, marks percentage, attendance percentage, and monthly family income. It validates the entered data and checks these conditions:

- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.
- An eligible student with marks of 90% or above receives a Full Scholarship.
- An eligible student with marks from 80% to below 90% receives a Partial Scholarship.
- If the student is not eligible, every failed condition is displayed.

### 2. `pharmacy_inventory_system.py`
Processes a user-specified number of medicines. For each medicine, it records the name, available stock, unit price, and quantity sold. It prevents sales above available stock, calculates the sale amount and remaining stock, warns when remaining stock is below 10, and calculates total revenue and the number of medicines needing restock.

## Python Concepts Used
- Variables and meaningful variable names
- `input()` and `print()`
- Numeric data types: `int` and `float`
- Arithmetic operators (`*`, `-`, `+=`)
- Conditional statements: `if`, `elif`/`else`
- `for` loops and `range()`
- `while` loops for input validation
- Conditions inside loops
- Counters and accumulators
- Exception handling with `try` and `except`
- String formatting

## How to Run
Python 3.8 or later is recommended. No external packages are required.

Open a terminal in this project folder and run either program separately:

```bash
python student_scholarship_system.py
```

```bash
python pharmacy_inventory_system.py
```

## Sample Input and Output

### Scholarship program — eligible student

**Sample input**
```text
Enter student's name: Ayesha
Enter marks percentage (0-100): 92
Enter attendance percentage (0-100): 90
Enter monthly family income (Rs.): 45000
```

**Expected report (key lines)**
```text
Student Name          : Ayesha
Marks                 : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 45,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : Full Scholarship
Reason                : All eligibility conditions are met.
```

### Pharmacy program — two medicines

**Sample input**
```text
How many medicines do you want to process? 2
Enter medicine name: Paracetamol
Enter available stock: 30
Enter price per unit (Rs.): 20
Enter quantity sold: 12
Enter medicine name: Cough Syrup
Enter available stock: 15
Enter price per unit (Rs.): 100
Enter quantity sold: 8
```

**Expected report (key lines)**
```text
Medicines Processed       : 2
Total Daily Revenue       : Rs. 1,040.00
Medicines Needing Restock : 1
```

## Unit Cases & Test Cases

The following are manual test cases.

### Task 1 — Scholarship test cases

| Test | Input / Scenario | Expected result | Test result |
|---|---|---|---|
| S1 | Marks 92, attendance 90, income 45,000 | Eligible; Full Scholarship | Pass — logic verified |
| S2 | Marks 85, attendance 86, income 50,000 | Eligible; Partial Scholarship | Pass — logic verified |
| S3 | Marks 79, attendance 90, income 40,000 | Not eligible; marks reason shown | Pass — logic verified |
| S4 | Marks 90, attendance 84, income 60,000 | Not eligible; attendance and income reasons shown | Pass — logic verified |
| S5 | Marks -1 or 101 | Reject value and ask again | Pass — validation verified |
| S6 | Blank name or negative income | Reject value and ask again | Pass — validation verified |

### Task 2 — Pharmacy test cases

| Test | Input / Scenario | Expected result | Test result |
|---|---|---|---|
| P1 | Stock 30, price 20, sold 12 | Sale Rs. 240; remaining stock 18; no warning | Pass — logic verified |
| P2 | Stock 15, price 100, sold 8 | Sale Rs. 800; remaining stock 7; low-stock warning | Pass — logic verified |
| P3 | Quantity sold is greater than stock | Reject sale quantity and ask again | Pass — validation verified |
| P4 | Stock 0, quantity sold 0 | Sale Rs. 0; remaining stock 0; low-stock warning | Pass — logic verified |
| P5 | Negative stock or price | Reject value and ask again | Pass — validation verified |
| P6 | Two medicines from sample above | Revenue Rs. 1,040; one medicine needs restock | Pass — calculation verified |


## Author Details
- **Name:** Muhammad Arslan
- **GitHub Username:** [https://github.com/muhammadarslan1364-hash]
- **Email:** [muhammadarslan1364@gmail.com]

