"""
Student Scholarship Eligibility System
Checks whether a student qualifies for a university scholarship based on
academic marks (%), attendance (%), and monthly family income (Rs.).
"""


def get_student_name():
    """Prompt until a non-empty student name is entered."""
    while True:
        name = input("Enter student's full name: ").strip()
        if not name:
            print("Invalid input: Student name cannot be empty. Please try again.")
        else:
            return name


def get_validated_number(prompt, min_value=0.0, max_value=None):
    """Prompt for a numeric value and validate that it falls within [min_value, max_value]."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
        except ValueError:
            print("Invalid input: Please enter a valid numeric value.")
            continue

        if value < min_value:
            print(f"Invalid input: Value cannot be less than {min_value}.")
        elif max_value is not None and value > max_value:
            print(f"Invalid input: Value cannot be greater than {max_value}.")
        else:
            return value


def evaluate_scholarship(marks, attendance, monthly_income):
    """
    Evaluate scholarship eligibility and tier using conditional statements.

    Eligibility criteria:
        - Marks >= 80%
        - Attendance >= 85%
        - Monthly family income <= Rs. 50,000

    Returns:
        tuple: (is_eligible: bool, scholarship_tier: str, failure_reasons: list[str])
    """
    min_marks = 80.0
    min_attendance = 85.0
    max_income = 50000.0

    failure_reasons = []

    # Check each eligibility condition independently so all failure reasons are captured
    if marks < min_marks:
        marks_shortfall = min_marks - marks
        failure_reasons.append(
            f"Marks ({marks:.2f}%) are below the required {min_marks:.0f}% "
            f"(short by {marks_shortfall:.2f}%)."
        )

    if attendance < min_attendance:
        attendance_shortfall = min_attendance - attendance
        failure_reasons.append(
            f"Attendance ({attendance:.2f}%) is below the required {min_attendance:.0f}% "
            f"(short by {attendance_shortfall:.2f}%)."
        )

    if monthly_income > max_income:
        income_excess = monthly_income - max_income
        failure_reasons.append(
            f"Monthly family income (Rs. {monthly_income:,.2f}) exceeds the maximum limit "
            f"of Rs. {max_income:,.2f} by Rs. {income_excess:,.2f}."
        )

    # Determine final eligibility and scholarship category
    if not failure_reasons:
        is_eligible = True
        if marks >= 90.0:
            scholarship_tier = "Full Scholarship"
        elif marks >= 80.0:
            scholarship_tier = "Partial Scholarship"
        else:
            scholarship_tier = "Not Eligible"
    else:
        is_eligible = False
        scholarship_tier = "Not Eligible"

    return is_eligible, scholarship_tier, failure_reasons


def print_evaluation_report(
    student_name, marks, attendance, monthly_income, is_eligible, scholarship_tier, failure_reasons
):
    """Display a formatted scholarship evaluation report."""
    print("\n" + "=" * 55)
    print("         SCHOLARSHIP EVALUATION REPORT")
    print("=" * 55)
    print(f"Student Name          : {student_name}")
    print(f"Marks Obtained        : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {monthly_income:,.2f}")
    print("-" * 55)

    if is_eligible:
        print("Eligibility Status    : ELIGIBLE")
        print(f"Awarded Tier          : {scholarship_tier}")
        if scholarship_tier == "Full Scholarship":
            print("Remarks               : Congratulations! You qualify for 100% scholarship coverage.")
        elif scholarship_tier == "Partial Scholarship":
            print("Remarks               : Congratulations! You qualify for partial scholarship coverage.")
    else:
        print("Eligibility Status    : NOT ELIGIBLE")
        print(f"Awarded Tier          : {scholarship_tier}")
        print("Reason(s) for Rejection:")
        for index, reason in enumerate(failure_reasons, start=1):
            print(f"  {index}. {reason}")

    print("=" * 55)


def main():
    """Run the Student Scholarship Eligibility System."""
    print("=== University Student Scholarship Eligibility System ===\n")

    student_name = get_student_name()
    marks = get_validated_number("Enter marks percentage (0 - 100): ", min_value=0.0, max_value=100.0)
    attendance = get_validated_number("Enter attendance percentage (0 - 100): ", min_value=0.0, max_value=100.0)
    monthly_income = get_validated_number("Enter monthly family income (Rs.): ", min_value=0.0)

    is_eligible, scholarship_tier, failure_reasons = evaluate_scholarship(
        marks, attendance, monthly_income
    )

    print_evaluation_report(
        student_name,
        marks,
        attendance,
        monthly_income,
        is_eligible,
        scholarship_tier,
        failure_reasons,
    )


if __name__ == "__main__":
    main()

