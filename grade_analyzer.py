# Student Grade Analyzer
# Enter marks for one or more students and get a performance report.

PASS_MARK = 40  # a student must get at least this in EVERY subject to pass


def get_number(message, minimum, maximum):
    """Keep asking until the user types a number between minimum and maximum."""
    while True:
        try:
            value = float(input(message))
        except ValueError:
            print("  Please type a number.")
            continue

        if minimum <= value <= maximum:
            return value
        print(f"  Please enter a value from {minimum} to {maximum}.")


def get_text(message):
    """Keep asking until the user types something."""
    while True:
        text = input(message).strip()
        if text:
            return text
        print("  This cannot be empty.")


def get_subjects():
    """Ask for the subject names and return them as a list."""
    subjects = []
    count = int(get_number("How many subjects? (1-10): ", 1, 10))
    while len(subjects) < count:
        name = get_text(f"Name of subject {len(subjects) + 1}: ")
        if name in subjects:
            print("  You already added that subject.")
        else:
            subjects.append(name)
    return subjects


def get_grade(mark):
    """Turn a mark out of 100 into a letter grade."""
    if mark >= 75:
        return "A"
    elif mark >= 65:
        return "B"
    elif mark >= 55:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"


def analyze_student(name, marks):
    """Calculate the results for one student. marks is {subject: mark}."""
    total = sum(marks.values())
    average = total / len(marks)

    failed_subjects = []
    for subject, mark in marks.items():
        if mark < PASS_MARK:
            failed_subjects.append(subject)

    if failed_subjects:
        status = "FAIL"
    else:
        status = "PASS"

    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": get_grade(average),
        "status": status,
        "failed_subjects": failed_subjects,
    }


def print_report(student):
    """Display the report for one student."""
    print("\n" + "=" * 40)
    print(f"REPORT: {student['name']}")
    print("=" * 40)
    for subject, mark in student["marks"].items():
        print(f"{subject:<20}{mark:>8.1f}{get_grade(mark):>6}")
    print("-" * 40)
    print(f"Total   : {student['total']:.1f} / {len(student['marks']) * 100}")
    print(f"Average : {student['average']:.2f}")
    print(f"Grade   : {student['grade']}")
    print(f"Status  : {student['status']}")
    best_subject = max(student["marks"], key=student["marks"].get)
    print(f"Best    : {best_subject}")
    if student["failed_subjects"]:
        print(f"Failed  : {', '.join(student['failed_subjects'])}")


def print_class_summary(students):
    """Display the overall results for all students."""
    class_total = 0
    passed = 0
    top_student = students[0]

    for student in students:
        class_total += student["average"]
        if student["status"] == "PASS":
            passed += 1
        if student["average"] > top_student["average"]:
            top_student = student

    print("\n" + "=" * 40)
    print("CLASS SUMMARY")
    print("=" * 40)
    print(f"Students        : {len(students)}")
    print(f"Class average   : {class_total / len(students):.2f}")
    print(f"Passed / Failed : {passed} / {len(students) - passed}")
    print(f"Highest average : {top_student['name']} ({top_student['average']:.2f})")


def main():
    print("STUDENT GRADE ANALYZER\n")
    subjects = get_subjects()
    students = []

    while True:
        name = get_text("\nStudent name: ")
        marks = {}
        for subject in subjects:
            marks[subject] = get_number(f"  {subject} mark (0-100): ", 0, 100)
        students.append(analyze_student(name, marks))

        again = input("Add another student? (y/n): ").strip().lower()
        if again != "y":
            break

    for student in students:
        print_report(student)
    print_class_summary(students)


if __name__ == "__main__":
    main()
