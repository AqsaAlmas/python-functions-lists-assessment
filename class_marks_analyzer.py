"""Task 2: Class Marks Analyzer."""

PASS_MARK = 50


def get_valid_count():
    # Asks for the number of students and re-asks until it is a positive whole number.
    while True:
        text = input("How many students are in the class? ").strip()
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("  Enter a whole number greater than 0.")


def get_valid_mark(student):
    # Asks for one student's mark and re-asks until it is a number from 0 to 100.
    while True:
        text = input(f"Enter marks for {student} (0-100): ").strip()
        try:
            mark = float(text)
        except ValueError:
            print("  Please enter a number, not text.")
            continue
        if 0 <= mark <= 100:
            return mark
        print("  Marks must be between 0 and 100.")


def collect_data(count):
    # Collects names and marks into two parallel lists using append().
    names = []
    marks = []
    for i in range(1, count + 1):
        name = input(f"Enter name of student {i}: ").strip().title()
        if name == "":
            name = f"Student {i}"
        names.append(name)
        marks.append(get_valid_mark(name))
    return names, marks


def students_with_mark(names, marks, target):
    # Returns the names of all students who scored exactly the target mark.
    result = []
    for i in range(len(marks)):
        if marks[i] == target:
            result.append(names[i])
    return result


def count_pass_fail(marks):
    # Counts how many marks are passing (>= 50) and failing.
    passed = 0
    for mark in marks:
        if mark >= PASS_MARK:
            passed += 1
    return passed, len(marks) - passed


def above_average(names, marks, average):
    # Returns the names of students scoring strictly above the class average.
    result = []
    for i in range(len(marks)):
        if marks[i] > average:
            result.append(names[i])
    return result


def print_sorted_marks(names, marks):
    # Prints marks from highest to lowest along with student names.
    pairs = []
    for i in range(len(marks)):
        pairs.append((marks[i], names[i]))
    print("\nMarks (highest to lowest):")
    for position, (mark, name) in enumerate(sorted(pairs, reverse=True), start=1):
        print(f"  {position}. {name:<15} {mark:.1f}")


def main():
    # Runs the program: input, analysis, report.
    print("--- Class Marks Analyzer ---")
    count = get_valid_count()
    names, marks = collect_data(count)

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    passed, failed = count_pass_fail(marks)

    print("\n========== CLASS REPORT ==========")
    print(f"Students        : {len(marks)}")
    print(f"Class average   : {average:.2f}")
    print(f"Highest mark    : {highest:.1f} by {', '.join(students_with_mark(names, marks, highest))}")
    print(f"Lowest mark     : {lowest:.1f} by {', '.join(students_with_mark(names, marks, lowest))}")
    print(f"Passed (>= {PASS_MARK}) : {passed}")
    print(f"Failed (< {PASS_MARK})  : {failed}")

    top = above_average(names, marks, average)
    print("Above average   : " + (", ".join(top) if top else "None"))

    print_sorted_marks(names, marks)


if __name__ == "__main__":
    main()
