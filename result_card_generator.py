"""Task 1: Student Result Card Generator."""

SUBJECT_COUNT = 5
PASS_MARK_PER_SUBJECT = 40   # any subject below this means overall Fail


def format_name(name):
    # Cleans a name: removes extra spaces and capitalises each word.
    return " ".join(name.strip().split()).title()


def get_valid_name():
    # Keeps asking until the student enters a non-empty name.
    while True:
        name = format_name(input("Enter student name: "))
        if name:
            return name
        print("  Name cannot be empty. Try again.")


def get_valid_roll():
    # Keeps asking until the roll number contains digits only.
    while True:
        roll = input("Enter roll number: ").strip()
        if roll.isdigit():
            return roll
        print("  Roll number must contain digits only. Try again.")


def get_valid_marks(subject):
    # Asks for one subject's marks and re-asks until it is a number from 0 to 100.
    while True:
        text = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            marks = float(text)
        except ValueError:
            print("  Please enter a number, not text.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("  Marks must be between 0 and 100.")


def calculate_percentage(total, max_total):
    # Returns the percentage obtained out of the maximum total.
    return (total / max_total) * 100


def get_grade(percentage):
    # Converts a percentage into a grade letter.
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
    return "Fail"


def get_result_status(marks_list, grade):
    # Returns "Fail" if any subject is below 40 or the grade is Fail, else "Pass".
    if min(marks_list) < PASS_MARK_PER_SUBJECT or grade == "Fail":
        return "Fail"
    return "Pass"


def print_result_card(name, roll, subjects, marks_list, total, max_total, percentage, grade, status):
    # Prints the formatted result card.
    line = "=" * 40
    print("\n" + line)
    print(f"{'STUDENT RESULT CARD':^40}")
    print(line)
    print(f"Name        : {name}")
    print(f"Roll Number : {roll}")
    print("-" * 40)
    for subject, marks in zip(subjects, marks_list):
        print(f"{subject:<20}{marks:>10.1f} / 100")
    print("-" * 40)
    print(f"Total       : {total:.1f} / {max_total}")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Grade       : {grade}")
    print(f"Result      : {status}")
    print(line)


def main():
    # Runs the program: collect input, calculate, show the card.
    print("--- Student Result Card Generator ---")
    name = get_valid_name()
    roll = get_valid_roll()

    subjects = []
    marks_list = []
    for i in range(1, SUBJECT_COUNT + 1):
        subject = input(f"Enter name of subject {i}: ").strip().title() or f"Subject {i}"
        subjects.append(subject)
        marks_list.append(get_valid_marks(subject))

    total = sum(marks_list)
    max_total = SUBJECT_COUNT * 100
    percentage = calculate_percentage(total, max_total)
    grade = get_grade(percentage)
    status = get_result_status(marks_list, grade)

    print_result_card(name, roll, subjects, marks_list, total, max_total, percentage, grade, status)


if __name__ == "__main__":
    main()
