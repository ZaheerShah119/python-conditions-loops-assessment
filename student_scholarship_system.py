
# Student Scholarship Eligibility System
# Task 1: Conditional Statements

# Scholarship criteria
MIN_MARKS = 80
MIN_ATTENDANCE = 85
MAX_INCOME = 50000
FULL_SCHOLARSHIP_MARKS = 90

print("=" * 45)
print(" STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
print("=" * 45)

# Get student name
student_name = input("Enter student name: ").strip()

if student_name == "":
    print("Error: Student name cannot be empty.")

else:
    try:
        # Get student information
        marks = float(input("Enter marks percentage: "))
        attendance = float(input("Enter attendance percentage: "))
        monthly_income = float(input("Enter monthly family income: "))

        # Validate input
        if marks < 0 or marks > 100:
            print("Error: Marks must be between 0 and 100.")

        elif attendance < 0 or attendance > 100:
            print("Error: Attendance must be between 0 and 100.")

        elif monthly_income < 0:
            print("Error: Income cannot be negative.")

        else:
            # Check eligibility conditions
            reasons = []

            if marks < MIN_MARKS:
                reasons.append("Marks are below 80%.")

            if attendance < MIN_ATTENDANCE:
                reasons.append("Attendance is below 85%.")

            if monthly_income > MAX_INCOME:
                reasons.append("Family income is above Rs. 50,000.")

            # Display evaluation report
            print("\n" + "=" * 45)
            print(" SCHOLARSHIP EVALUATION REPORT")
            print("=" * 45)

            print("Student Name:", student_name)
            print("Marks:", marks, "%")
            print("Attendance:", attendance, "%")
            print("Monthly Income: Rs.", monthly_income)

            if len(reasons) == 0:
                print("Eligibility: Eligible")

                if marks >= FULL_SCHOLARSHIP_MARKS:
                    print("Scholarship: Full Scholarship")

                elif marks >= MIN_MARKS:
                    print("Scholarship: Partial Scholarship")

            else:
                print("Eligibility: Not Eligible")
                print("Reasons:")

                for reason in reasons:
                    print("-", reason)

            print("=" * 45)

    except ValueError:
        print("Error: Please enter valid numeric values.")
