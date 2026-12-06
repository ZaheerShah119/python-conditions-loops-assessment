# Python Conditions and Loops Assessment

## 1. Project Overview

This project is developed as part of the Python Conditions and Loops Assessment.

It consists of two independent Python applications that demonstrate the practical use of conditional statements, loops, input validation, arithmetic operations, counters, and accumulators.

The project focuses on solving real-world problems through simple, structured, and user-friendly Python programs.

## 2. Programs Description

### Task 1: Student Scholarship Eligibility System

The Student Scholarship Eligibility System evaluates a student's eligibility for a university scholarship based on four inputs:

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

- Accepts student information from the user.
- Validates marks and attendance between 0 and 100.
- Ensures monthly family income is not negative.
- Checks all scholarship eligibility conditions.
- Displays specific reasons when a student is not eligible.
- Generates a complete scholarship evaluation report.

### Task 2: Smart Pharmacy Inventory and Sales System

The Smart Pharmacy Inventory and Sales System manages medicine sales and monitors remaining inventory.

**Main Features**

- Processes multiple medicines using a `for` loop.
- Accepts medicine name, available stock, unit price, and quantity sold.
- Validates medicine stock, price, and sales quantity.
- Prevents selling more medicines than available stock.
- Calculates individual medicine sale amounts.
- Calculates remaining stock after each sale.
- Displays a low-stock warning when remaining stock is below 10.
- Calculates total daily revenue using an accumulator.
- Counts medicines requiring restocking.
- Generates a final pharmacy sales report.

## 3. Python Concepts Used

The following Python concepts are used in the project:

- Variables and constants
- `input()` and `print()` functions
- `if`, `elif`, and `else` statements
- `for` loops and `range()`
- Input validation
- `try` and `except` exception handling
- Lists
- Arithmetic operators
- Counters
- Accumulators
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

Each Python file represents a separate assessment task, while the README file provides project documentation, execution instructions, and testing details.

## 5. Requirements and Execution

**Requirements**

- Python 3.11 or above
- Visual Studio Code (recommended)

**Steps to Run**

1. Download or clone the project repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Run the required Python program.

**Run Task 1:**

```bash
python student_scholarship_system.py
```

**Run Task 2:**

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

**Calculation**

- Panadol: 15 × 20 = Rs. 300
- Calpol: 5 × 100 = Rs. 500
- Total Revenue: Rs. 800
- Calpol Remaining Stock: 7 (Low Stock)

## 7. Unit Testing and Test Cases

Both programs are designed to handle normal inputs, boundary values, and invalid inputs.

### Task 1: Scholarship System Test Cases

| Test | Marks | Attendance | Income | Expected Result |
|---|---:|---:|---:|---|
| 1 | 95 | 90 | 40000 | Full Scholarship |
| 2 | 85 | 90 | 45000 | Partial Scholarship |
| 3 | 75 | 90 | 40000 | Not Eligible: Marks |
| 4 | 95 | 80 | 40000 | Not Eligible: Attendance |
| 5 | 95 | 90 | 60000 | Not Eligible: Income |
| 6 | 75 | 80 | 60000 | Not Eligible: All Three Conditions |
| 7 | 80 | 85 | 50000 | Partial Scholarship |

### Task 2: Pharmacy System Test Cases

| Test | Stock | Price | Quantity Sold | Expected Result |
|---|---:|---:|---:|---|
| 8 | 50 | 20 | 15 | Sale Rs. 300, Remaining Stock 35 |
| 9 | 12 | 100 | 5 | Sale Rs. 500, Low Stock Warning |
| 10 | 20 | 10 | 25 | Invalid Sale Rejected |

### Actual Test Results

The following tests have already been executed successfully:

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Task 1 - Sample Test | Partial Scholarship | Partial Scholarship (82% marks) | Passed |
| Task 2 - Sales Test | Sale Rs. 300, Stock 35 | Sale Rs. 300, Stock 35 | Passed |
| Task 2 - Low Stock Test | Low Stock Warning | Low Stock Warning, Stock 7 | Passed |
| Task 2 - Revenue Test | Total Revenue Rs. 800 | Total Revenue Rs. 800 | Passed |

**Testing Note:** The remaining test scenarios are included in the test plan and must be executed before their results can be marked as Passed.

## 8. Author Details

- **Name:** Zaheer Shah
- **GitHub Username:** ZaheerShah119
- **Email:** syedzaheershah2026@gmail.com
- **GitHub Repository:** https://github.com/ZaheerShah119/python-conditions-loops-assessment

## 9. Conclusion

This project demonstrates the practical implementation of Python conditional statements and loops through two real-world applications.

The Student Scholarship Eligibility System evaluates student scholarship eligibility using multiple conditions, while the Smart Pharmacy Inventory and Sales System processes medicine sales, calculates revenue, and monitors inventory levels.

Both programs are developed as separate Python applications using Python 3.11. The project demonstrates fundamental programming concepts, input validation, logical decision-making, and practical problem-solving.
