# Student Result Card Generator
# Creates a formatted result card for one student with input validation.


def format_name(name):
    # Remove extra spaces and convert the name to title case.
    return name.strip().title()


def get_valid_marks(subject):
    # Ask for marks in a subject until a valid number between 0 and 100 is entered.
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Invalid input! Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def calculate_percentage(total, max_total):
    # Calculate and return the percentage from total marks and maximum marks.
    return (total / max_total) * 100


def get_grade(percentage):
    # Return the grade based on the percentage score.
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def main():
    # Get and validate student name
    while True:
        raw_name = input("Enter student name: ")
        name = format_name(raw_name)
        if name != "":
            break
        print("Invalid input! Name cannot be empty.")

    # Get and validate roll number (digits only)
    while True:
        roll_number = input("Enter roll number (digits only): ").strip()
        if roll_number.isdigit():
            break
        print("Invalid input! Roll number must contain digits only.")

    # Define 5 subjects and collect marks
    subjects = ["Mathematics", "English", "Science", "Computer", "Urdu"]
    marks_list = []

    for subject in subjects:
        marks = get_valid_marks(subject)
        marks_list.append(marks)

    # Calculate total, percentage, and grade
    total_marks = sum(marks_list)
    max_total = len(subjects) * 100
    percentage = calculate_percentage(total_marks, max_total)
    grade = get_grade(percentage)

    # Result is Fail if any subject is below 40 or overall percentage is below 50
    failed_any_subject = False
    for mark in marks_list:
        if mark < 40:
            failed_any_subject = True
            break

    if failed_any_subject or percentage < 50:
        result_status = "Fail"
    else:
        result_status = "Pass"

    # Print the formatted result card using f-strings
    print("\n" + "=" * 42)
    print("           STUDENT RESULT CARD")
    print("=" * 42)
    print(f"{'Name':<12}: {name}")
    print(f"{'Roll Number':<12}: {roll_number}")
    print("-" * 42)
    for i in range(len(subjects)):
        print(f"{subjects[i]:<12}: {marks_list[i]:g} / 100")
    print("-" * 42)
    print(f"{'Total Marks':<12}: {total_marks:g} / {max_total}")
    print(f"{'Percentage':<12}: {percentage:.2f}%")
    print(f"{'Grade':<12}: {grade}")
    print(f"{'Result':<12}: {result_status}")
    print("=" * 42)


if __name__ == "__main__":
    main()
