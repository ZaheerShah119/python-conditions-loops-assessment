
# Student Scholarship Eligibility System
# Task 1: Conditional Statements

# Scholarship eligibility criteria
MIN_MARKS = 80
MIN_ATTENDANCE = 85
MAX_INCOME = 50000
FULL_SCHOLARSHIP_MARKS = 90

print("=" * 50)
print("       STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
print("=" * 50)

# Get student name
student_name = input("Enter student name: ").strip()

if student_name == "":
    print("Error: Student name cannot be empty.")

else:
    try:
        # Get student details
        marks = float(input("Enter marks percentage: "))
        attendance = float(input("Enter attendance percentage: "))
        monthly_income = float(input("Enter monthly family income: "))

        # Validate input values
        if marks < 0 or marks > 100:
            print("Error: Marks must be between 0 and 100.")

        elif attendance < 0 or attendance > 100:
            print("Error: Attendance must be between 0 and 100.")

        elif monthly_income < 0:
            print("Error: Monthly income cannot be negative.")

        else:
            # Initialize list for eligibility reasons
            reasons = []

            # Check all scholarship conditions
            if marks < MIN_MARKS:
                reasons.append("Marks are below 80%.")

            if attendance < MIN_ATTENDANCE:
                reasons.append("Attendance is below 85%.")

            if monthly_income > MAX_INCOME:
                reasons.append("Family income is above Rs. 50,000.")

            # Display scholarship evaluation report
            print("\n" + "=" * 50)
            print("          SCHOLARSHIP EVALUATION REPORT")
            print("=" * 50)

            print("Student Name:", student_name)
            print("Marks:", marks, "%")
            print("Attendance:", attendance, "%")
            print("Monthly Family Income: Rs.", monthly_income)

            # Determine scholarship eligibility
            if len(reasons) == 0:
                print("\nEligibility: Eligible")

                if marks >= FULL_SCHOLARSHIP_MARKS:
                    print("Scholarship: Full Scholarship")

                else:
                    print("Scholarship: Partial Scholarship")

            else:
                print("\nEligibility: Not Eligible")
                print("Reasons for Rejection:")

                for reason in reasons:
                    print("-", reason)

            print("=" * 50)

    except ValueError:
        print("Error: Please enter valid numeric values.")

