# Class Marks Analyzer
# Collects student names and marks, then analyzes class performance using lists.


def get_positive_int(prompt):
    # Ask for a positive whole number until a valid value is entered.
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Invalid input! Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def get_valid_marks(student_name):
    # Ask for a student's marks until a valid number between 0 and 100 is entered.
    while True:
        try:
            marks = float(input(f"Enter marks for {student_name} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Invalid input! Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def calculate_average(marks_list):
    # Calculate and return the average of a list of marks.
    return sum(marks_list) / len(marks_list)


def count_pass_fail(marks_list):
    # Count and return the number of students who passed (50+) and failed.
    passed = 0
    failed = 0
    for mark in marks_list:
        if mark >= 50:
            passed += 1
        else:
            failed += 1
    return passed, failed


def get_above_average_students(names, marks, average):
    # Return a list of names of students who scored above the class average.
    above_avg = []
    for i in range(len(marks)):
        if marks[i] > average:
            above_avg.append(names[i])
    return above_avg


def main():
    num_students = get_positive_int("How many students are in the class? ")

    names = []
    marks = []

    # Collect names and marks for each student
    for i in range(num_students):
        while True:
            name = input(f"Enter name of student {i + 1}: ").strip().title()
            if name != "":
                break
            print("Invalid input! Name cannot be empty.")

        student_marks = get_valid_marks(name)
        names.append(name)
        marks.append(student_marks)

    # Analyze class marks using list functions
    average = calculate_average(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)
    passed_count, failed_count = count_pass_fail(marks)
    above_average_students = get_above_average_students(names, marks, average)
    sorted_marks = sorted(marks, reverse=True)

    # Find all students who scored the highest and lowest marks
    top_scorers = []
    low_scorers = []
    for i in range(len(marks)):
        if marks[i] == highest_mark:
            top_scorers.append(names[i])
        if marks[i] == lowest_mark:
            low_scorers.append(names[i])

    # Display analysis report
    print("\n" + "=" * 45)
    print("            CLASS MARKS ANALYSIS")
    print("=" * 45)
    print(f"Total Students : {len(names)}")
    print(f"Class Average  : {average:.2f}")
    print(f"Highest Marks  : {highest_mark:g} (Scored by: {', '.join(top_scorers)})")
    print(f"Lowest Marks   : {lowest_mark:g} (Scored by: {', '.join(low_scorers)})")
    print(f"Passed (50+)   : {passed_count}")
    print(f"Failed (<50)   : {failed_count}")

    print("\nStudents Above Class Average:")
    if len(above_average_students) > 0:
        for student in above_average_students:
            print(f"- {student}")
    else:
        print("- None")

    print("\nMarks Sorted (Highest to Lowest):")
    for mark in sorted_marks:
        print(f"- {mark:g}")
    print("=" * 45)


if __name__ == "__main__":
    main()
