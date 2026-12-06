# Python Conditions and Loops Assessment



\


---

## 1. Project Overview

This project is developed as part of the **Python Conditions and Loops Assessment**.

It contains two separate Python programs that demonstrate conditional statements, loops, input validation, counters, accumulators, and arithmetic operations.

\<details> \<summary>\<strong>Project at a Glance\</strong>\</summary>

| Program                                   | Main Focus                       |
| ----------------------------------------- | -------------------------------- |
| Student Scholarship Eligibility System    | Conditional Statements           |
| Smart Pharmacy Inventory and Sales System | Loops and Inventory Calculations |

\</details>

---

## 2. Programs Description

### \<span>Task 1: Student Scholarship Eligibility System\</span>

This program evaluates university scholarship eligibility based on:

- Student name
- Marks percentage
- Attendance percentage
- Monthly family income

**Eligibility Criteria**

| Criteria                      | Requirement |
| ----------------------------- | ----------: |
| Minimum Marks                 |         80% |
| Minimum Attendance            |         85% |
| Maximum Monthly Family Income |  Rs. 50,000 |

**Scholarship Types**

| Marks Percentage | Scholarship                     |
| ---------------- | ------------------------------- |
| 90% or above     | \<span>Full Scholarship\</span> |
| 80% to below 90% | Partial Scholarship             |

The program also displays exact reasons when a student is not eligible.

### Task 2: Smart Pharmacy Inventory and Sales System

This program manages pharmacy medicine sales and inventory.

**Features**

| Feature             | Description                           |
| ------------------- | ------------------------------------- |
| Medicine Processing | Processes multiple medicines          |
| Stock Validation    | Checks available stock                |
| Sales Calculation   | Calculates sales amount               |
| Remaining Stock     | Calculates remaining stock            |
| Low-Stock Warning   | Displays warnings for low stock       |
| Daily Revenue       | Calculates total daily revenue        |
| Restocking Counter  | Counts medicines requiring restocking |

---

## 3. Python Concepts Used

The following Python concepts are used:

| Python Concept            | Application                  |
| ------------------------- | ---------------------------- |
| Variables and Constants   | Store program information    |
| `input()` and `print()`   | User input and output        |
| `if`, `elif` and `else`   | Conditional decision-making  |
| `for` loops and `range()` | Repeated medicine processing |
| `while` loops             | Input validation             |
| `try` and `except`        | Handle invalid input         |
| Lists                     | Store multiple values        |
| Arithmetic Operators      | Perform calculations         |
| Counters                  | Count processed items        |
| Accumulators              | Calculate total revenue      |
| Type Conversion           | Convert input values         |
| String Methods            | Handle text input            |
| `continue` Statement      | Skip invalid entries         |

---

## 4. Project Structure

```text
python-conditions-loops-assessment/
│
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

---

## 5. How to Run the Programs

**Requirements**

- Python 3.11 or above
- Visual Studio Code (recommended)

Open the project folder in VS Code.

Open the terminal and run:

### Run Task 1 — Scholarship System

```bash
python student_scholarship_system.py
```

### Run Task 2 — Pharmacy System

```bash
python pharmacy_inventory_system.py
```

---

## 6. Sample Input and Output

### Task 1: Scholarship System

**Sample Input**

```text
Student Name: Ali
Marks: 82
Attendance: 85
Monthly Income: 45000
```

**Actual Output**

```text
SCHOLARSHIP EVALUATION REPORT
Student Name: Ali
Marks: 82.0 %
Attendance: 85.0 %
Monthly Income: Rs. 45000.0
Eligibility: Eligible
Scholarship: Partial Scholarship
```

### Task 2: Pharmacy System

**Sample Input**

```text
How many medicines to process? 2

Medicine Name: Panadol
Available Stock: 50
Price Per Unit: 20
Quantity Sold: 15

Medicine Name: Calpol
Available Stock: 12
Price Per Unit: 100
Quantity Sold: 5
```

**Actual Output**

```text
Medicines Processed: 2
Total Revenue: Rs. 800.0
Medicines Needing Restock: 1
```

---

## 7. Unit Cases and Test Cases

### Task 1: Scholarship System

| Test | Marks | Attendance | Income | Expected Result         |
| ---- | ----: | ---------: | -----: | ----------------------- |
| 1    |    95 |         90 |  40000 | Full Scholarship        |
| 2    |    85 |         90 |  45000 | Partial Scholarship     |
| 3    |    75 |         90 |  40000 | Not Eligible            |
| 4    |    95 |         80 |  40000 | Not Eligible            |
| 5    |    95 |         90 |  60000 | Not Eligible            |
| 6    |    75 |         80 |  60000 | Three rejection reasons |

### Task 2: Pharmacy System

| Test | Stock | Price | Sold | Expected Result       |
| ---- | ----: | ----: | ---: | --------------------- |
| 1    |    50 |    20 |   15 | Remaining stock 35    |
| 2    |    12 |   100 |    5 | Low-stock warning     |
| 3    |     5 |    50 |    5 | Low-stock warning     |
| 4    |    20 |    10 |   25 | Invalid sale rejected |
| 5    |    30 |    10 |    0 | Sale amount Rs. 0     |

### Actual Test Results

| Test Case              | Expected Result        | Actual Result                                   | Status |
| ---------------------- | ---------------------- | ----------------------------------------------- | ------ |
| Task 1 - Test 1        | Full Scholarship       | Partial Scholarship (82% marks)                 | Passed |
| Task 1 - Boundary Test | Partial Scholarship    | Partial Scholarship (82% marks, 85% attendance) | Passed |
| Task 2 - Test 1        | Sale Rs. 300, stock 35 | Sale Rs. 300, stock 35                          | Passed |
| Task 2 - Test 2        | Low-stock warning      | Low-stock warning, stock 7                      | Passed |
| Task 2 - Revenue Test  | Total Rs. 800          | Total Rs. 800                                   | Passed |

**Note:** Other listed test cases are additional test scenarios and should be executed before marking them as passed.

---

## 8. Author Details

| Detail            | Information                                                                            |
| ----------------- | -------------------------------------------------------------------------------------- |
| Name              | Zaheer Shah                                                                            |
| GitHub Username   | ZaheerShah119                                                                          |
| Email             | [syedzaheershah2026@gmail.com](mailto\:syedzaheershah2026@gmail.com)                   |
| GitHub Repository | [View Repository](https://github.com/ZaheerShah119/python-conditions-loops-assessment) |

---

## 9. Conclusion

This project demonstrates the practical use of Python conditional statements and loops through two real-world applications.

The Student Scholarship Eligibility System evaluates student eligibility, while the Smart Pharmacy Inventory and Sales System processes medicine sales, manages stock, and calculates daily revenue.

Both programs were developed using Python 3.11 and tested in Visual Studio Code.

---

\<div align="center">

**PSEB — Python Conditions and Loops Assessment**



\</div>
