# Python Conditions and Loops Assessment

\<div align="center">



\


**A Python programming project demonstrating conditional statements, loops, input validation, calculations, and reporting.**

\</div>

---

## 01. Project Overview

This project is developed as part of the **PSEB Python Conditions and Loops Assessment**.

It contains two independent Python programs based on practical scenarios:

| Program                                   | Main Topic             |
| ----------------------------------------- | ---------------------- |
| Student Scholarship Eligibility System    | Conditional Statements |
| Smart Pharmacy Inventory and Sales System | Loops and Accumulators |

The programs demonstrate fundamental Python programming skills through user input, decision-making, calculations, validation, and reports.

## 02. Project Objectives

- Understand conditional statements: `if`, `elif`, and `else`.
- Implement `for` loops and `range()`.
- Validate user input and handle invalid values.
- Perform calculations using arithmetic operators.
- Apply counters and accumulators.
- Write readable and structured Python code.

## 03. Programs Description

### 3.1 Student Scholarship Eligibility System

\<details>
\<summary>\<strong>View program details\</strong>\</summary>

This program evaluates university scholarship eligibility based on student marks, attendance, and monthly family income.

**Eligibility Criteria**

| Requirement           |  Minimum / Maximum |
| --------------------- | -----------------: |
| Marks                 |        80% minimum |
| Attendance            |        85% minimum |
| Monthly Family Income | Rs. 50,000 maximum |

**Scholarship Categories**

| Category            | Conditions                                                    |
| ------------------- | ------------------------------------------------------------- |
| Full Scholarship    | Marks 90% or above and all eligibility criteria satisfied     |
| Partial Scholarship | Marks 80% to below 90% and all eligibility criteria satisfied |
| Not Eligible        | One or more eligibility criteria not satisfied                |

**Input Validation**

- Student name must not be empty.
- Marks must be between 0 and 100.
- Attendance must be between 0 and 100.
- Income must not be negative.

The program displays a complete scholarship evaluation report and explains the reasons for ineligibility.

\</details>

### 3.2 Smart Pharmacy Inventory and Sales System

\<details> \<summary>\<strong>View program details\</strong>\</summary>

This program processes multiple medicines and calculates daily pharmacy sales.

**Main Features**

- Accepts the number of medicines to process.
- Uses a `for` loop to process each medicine.
- Takes medicine name, stock, price per unit, and quantity sold.
- Checks that the sold quantity is available in stock.
- Calculates sale amount and remaining stock.
- Displays a warning when remaining stock is below 10.
- Uses an accumulator to calculate total revenue.
- Counts medicines requiring restocking.
- Displays a final sales and inventory report.

\</details>

## 04. Python Concepts Used

| Concept              | Purpose                                |
| -------------------- | -------------------------------------- |
| Variables            | Store student and medicine information |
| Constants            | Define scholarship criteria            |
| `input()`            | Accept user information                |
| `print()`            | Display reports                        |
| `if`, `elif`, `else` | Apply decision-making conditions       |
| `for` loop           | Process multiple medicines             |
| `range()`            | Control loop iterations                |
| Lists                | Store ineligibility reasons            |
| Arithmetic Operators | Calculate revenue and remaining stock  |
| Counters             | Track processed and restock medicines  |
| Accumulators         | Calculate total revenue                |
| `try` and `except`   | Handle invalid numeric input           |
| `continue`           | Skip invalid medicine entries          |
| Type Conversion      | Convert input into numeric values      |

## 05. Project Structure

```text
python-conditions-loops-assessment/
│
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## 06. Requirements and Installation

**Requirements**

- Python 3.11 or later
- Visual Studio Code (recommended)
- Command Prompt or Terminal

**Step 1 — Clone Repository**

```bash
git clone https://github.com/ZaheerShah119/python-conditions-loops-assessment.git
```

**Step 2 — Open Project Folder**

```bash
cd python-conditions-loops-assessment
```

**Step 3 — Run Scholarship Program**

```bash
python student_scholarship_system.py
```

**Step 4 — Run Pharmacy Program**

```bash
python pharmacy_inventory_system.py
```

Both programs run independently.

## 07. Sample Input and Output

### Scholarship System

**Sample Input**

```text
Student Name: Ali
Marks Percentage: 82
Attendance Percentage: 85
Monthly Family Income: 45000
```

**Expected Result**

```text
Scholarship Status: Eligible
Scholarship Category: Partial Scholarship
```

### Pharmacy System

**Sample Input**

| Medicine | Stock | Price per Unit | Quantity Sold |
| -------- | ----: | -------------: | ------------: |
| Panadol  |    50 |         Rs. 20 |            15 |
| Calpol   |    12 |        Rs. 100 |             5 |

**Expected Calculations**

| Medicine | Sale Amount | Remaining Stock |
| -------- | ----------: | --------------: |
| Panadol  |     Rs. 300 |              35 |
| Calpol   |     Rs. 500 |               7 |

**Expected Final Report**

| Report Item               |  Result |
| ------------------------- | ------: |
| Medicines Processed       |       2 |
| Total Revenue             | Rs. 800 |
| Medicines Needing Restock |       1 |

Calpol requires restocking because its remaining stock is below 10.

## 08. Test Cases and Test Results

### 8.1 Scholarship Test Cases

| Test | Marks | Attendance |     Income | Expected Result     |
| ---- | ----: | ---------: | ---------: | ------------------- |
| 1    |   95% |        90% | Rs. 40,000 | Full Scholarship    |
| 2    |   82% |        85% | Rs. 45,000 | Partial Scholarship |
| 3    |   75% |        90% | Rs. 40,000 | Not Eligible        |
| 4    |   90% |        80% | Rs. 40,000 | Not Eligible        |
| 5    |   90% |        90% | Rs. 60,000 | Not Eligible        |

### 8.2 Pharmacy Test Cases

| Test | Stock |   Price | Sold | Expected Result     |
| ---- | ----: | ------: | ---: | ------------------- |
| 1    |    50 |  Rs. 20 |   15 | Remaining stock: 35 |
| 2    |    12 | Rs. 100 |    5 | Low-stock warning   |
| 3    |    10 |  Rs. 50 |   10 | Remaining stock: 0  |
| 4    |    20 |  Rs. 30 |   25 | Invalid quantity    |

### 8.3 Recorded Execution Results

| Program     | Test Input           | Actual Result              | Status |
| ----------- | -------------------- | -------------------------- | ------ |
| Scholarship | 82%, 85%, Rs. 45,000 | Partial Scholarship        | Passed |
| Pharmacy    | Panadol and Calpol   | Rs. 800 revenue; 1 restock | Passed |

*Only the recorded execution tests above are marked as Passed. Other test cases are provided for additional testing.*

## 09. Author Details

| Detail          | Information                                                                                   |
| --------------- | --------------------------------------------------------------------------------------------- |
| Name            | Zaheer Shah                                                                                   |
| GitHub Username | ZaheerShah119                                                                                 |
| Email           | [syedzaheershah2026@gmail.com](mailto\:syedzaheershah2026@gmail.com)                          |
| Repository      | [View GitHub Repository](https://github.com/ZaheerShah119/python-conditions-loops-assessment) |

---

\<div align="center">

**PSEB Python Conditions and Loops Assessment**

*Developed using Python 3.11*



\</div>
