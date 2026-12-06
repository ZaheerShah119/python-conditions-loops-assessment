# Python Conditions and Loops Assessment

## 1. Project Overview

This project is developed as part of the Python Conditions and Loops Assessment.

It consists of two independent Python applications designed to demonstrate the practical implementation of fundamental Python programming concepts, including conditional statements, loops, input validation, arithmetic operations, counters, and accumulators.

The project focuses on solving real-world problems through structured, reliable, and user-friendly programs.

## 2. Programs Description

### Task 1: Student Scholarship Eligibility System

This program evaluates university scholarship eligibility using the following information:

- Student name
- Marks percentage
- Attendance percentage
- Monthly family income

**Eligibility Criteria**

| Requirement | Condition |
|---|---:|
| Minimum Marks | 80% |
| Minimum Attendance | 85% |
| Maximum Monthly Family Income | Rs. 50,000 |

**Scholarship Categories**

| Marks Percentage | Scholarship Type |
|---|---|
| 90% or above | Full Scholarship |
| 80% to below 90% | Partial Scholarship |

**Main Features**

- Accepts student information.
- Validates marks and attendance between 0 and 100.
- Rejects negative monthly income.
- Checks all three eligibility conditions.
- Identifies individual reasons for ineligibility.
- Assigns Full or Partial Scholarship to eligible students.
- Displays a complete scholarship evaluation report.

### Task 2: Smart Pharmacy Inventory and Sales System

This program manages medicine sales and monitors pharmacy inventory.

**Main Features**

- Processes multiple medicines using a `for` loop.
- Accepts medicine name, available stock, unit price, and quantity sold.
- Validates stock, price, and sales quantity.
- Prevents sales exceeding available stock.
- Calculates individual sales amounts.
- Calculates remaining medicine stock.
- Displays low-stock warnings when remaining stock is below 10.
- Calculates total revenue using an accumulator.
- Counts medicines requiring restocking.
- Displays a final pharmacy report.

## 3. Python Concepts Used

- Variables and constants
- Input and output functions
- Conditional statements (`if`, `elif`, `else`)
- `for` loops and `range()`
- Input validation
- Exception handling (`try` and `except`)
- Lists
- Arithmetic operators
- Counters and accumulators
- Type conversion
- `continue` statement

## 4. Project Structure

```text
python-conditions-loops-assessment/
|
|-- student_scholarship_system.py
|-- pharmacy_inventory_system.py
|-- README.md
```

Each Python file contains one independent assessment task. The README file documents the project, execution instructions, sample outputs, and test scenarios.

## 5. Requirements and Execution

**Requirements**

- Python 3.11 or above
- Visual Studio Code (recommended)

**Execution Steps**

1. Download or clone the GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Execute the required program.

**Run Task 1**

```bash
python student_scholarship_system.py
```

**Run Task 2**

```bash
python pharmacy_inventory_system.py
```

## 6. Sample Input and Output

### Task 1: Student Scholarship Eligibility System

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

**Result:** The student qualifies for a Partial Scholarship.

### Task 2: Smart Pharmacy Inventory and Sales System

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

**Actual Final Report**

```text
Medicines Processed: 2
Total Revenue: Rs. 800.0
Medicines Needing Restock: 1
```

**Sales Calculation**

| Medicine | Calculation | Sale Amount |
|---|---:|---:|
| Panadol | 15 × 20 | Rs. 300 |
| Calpol | 5 × 100 | Rs. 500 |
| **Total** | | **Rs. 800** |

Calpol has 7 units remaining, so it requires restocking.

## 7. Unit Testing and Test Cases

The following test plan covers normal inputs, boundary conditions, eligibility decisions, invalid values, stock calculations, and revenue calculations.

### Task 1: Student Scholarship Eligibility System — 10 Test Cases

| Test | Marks | Attendance | Income (Rs.) | Expected Result |
|---|---:|---:|---:|---|
| 1 | 95 | 90 | 40000 | Full Scholarship |
| 2 | 85 | 90 | 45000 | Partial Scholarship |
| 3 | 75 | 90 | 40000 | Not Eligible: Marks |
| 4 | 95 | 80 | 40000 | Not Eligible: Attendance |
| 5 | 95 | 90 | 60000 | Not Eligible: Income |
| 6 | 75 | 80 | 60000 | Not Eligible: All Three Conditions |
| 7 | 80 | 85 | 50000 | Partial Scholarship |
| 8 | 90 | 85 | 50000 | Full Scholarship |
| 9 | 100 | 100 | 0 | Full Scholarship |
| 10 | 79 | 84 | 50001 | Not Eligible: All Three Conditions |

### Task 2: Smart Pharmacy Inventory and Sales System — 10 Test Cases

| Test | Stock | Price (Rs.) | Quantity Sold | Expected Result |
|---|---:|---:|---:|---|
| 1 | 50 | 20 | 15 | Sale Rs. 300, Remaining Stock 35 |
| 2 | 12 | 100 | 5 | Sale Rs. 500, Low Stock Warning |
| 3 | 5 | 50 | 5 | Sale Rs. 250, Remaining Stock 0, Low Stock |
| 4 | 20 | 10 | 25 | Invalid Sale Rejected |
| 5 | 30 | 10 | 0 | Sale Rs. 0, Remaining Stock 30 |
| 6 | 10 | 25 | 10 | Sale Rs. 250, Remaining Stock 0 |
| 7 | 9 | 15 | 0 | Low Stock Warning |
| 8 | 100 | 5 | 40 | Sale Rs. 200, Remaining Stock 60 |
| 9 | 20 | 0 | 5 | Invalid Price Rejected, if zero price is not allowed |
| 10 | 50 | 20 | 10 | Sale Rs. 200, Remaining Stock 40 |

### Actual Test Results

The following tests have already been executed successfully:

| Executed Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Scholarship Sample | Partial Scholarship | Partial Scholarship | Passed |
| Pharmacy Sales | Sale Rs. 300, Stock 35 | Sale Rs. 300, Stock 35 | Passed |
| Pharmacy Low Stock | Low Stock Warning | Low Stock Warning, Stock 7 | Passed |
| Pharmacy Revenue | Total Rs. 800 | Total Rs. 800 | Passed |

**Testing Note:** The remaining test cases are planned scenarios. Execute them using the Python programs before recording their actual results as Passed. Invalid-price and boundary tests must also match the validation rules implemented in the source code.

## 8. Author Details

- **Name:** Zaheer Shah
- **GitHub Username:** ZaheerShah119
- **Email:** syedzaheershah2026@gmail.com
- **GitHub Repository:** https://github.com/ZaheerShah119/python-conditions-loops-assessment

## 9. Conclusion

This project demonstrates the practical application of Python conditional statements, loops, input validation, and arithmetic operations through two real-world applications.

The Student Scholarship Eligibility System evaluates scholarship eligibility using multiple conditions, while the Smart Pharmacy Inventory and Sales System processes medicine sales, calculates revenue, and monitors inventory levels.

Both programs are developed as separate Python applications using Python 3.11. The project provides practical experience in logical decision-making, validation, iteration, and problem-solving.
