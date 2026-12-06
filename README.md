# Python Functions, Strings and Lists Assessment

## Overview
Two console programs written in Python:
1. **Result Card Generator**: builds a result card for one student.
2. **Class Marks Analyzer**: analyses the marks of a whole class.

## Description of the Programs

### 1. `result_card_generator.py`
Asks for the student's name, roll number and marks in 5 subjects, then prints a formatted result card.
- `format_name(name)`: cleans the name using `.strip()` and `.title()`
- `get_valid_marks(subject)`: asks for marks and re-asks until the value is a number from 0 to 100
- `calculate_percentage(total, max_total)`: returns the percentage
- `get_grade(percentage)`: A+ (90+), A (80-89), B (70-79), C (60-69), D (50-59), Fail (below 50)
- `get_result_status(marks_list, grade)`: Fail if any subject is below 40 (whatever the percentage), otherwise Pass
- The roll number is validated with `.isdigit()`

### 2. `class_marks_analyzer.py`
Asks how many students are in the class, stores names and marks in two lists, then reports:
- class average, highest and lowest marks, and who scored them (ties are all shown)
- number of students who passed (50 or more) and failed
- students above the class average
- all marks sorted from highest to lowest

Functions: `get_valid_count`, `get_valid_mark`, `collect_data`, `students_with_mark`, `count_pass_fail`, `above_average`, `print_sorted_marks`.

## Python Concepts Used
- Functions: `def`, parameters, `return`, `main()` and `if __name__ == "__main__"`
- Strings: `.strip()`, `.title()`, `.split()`, `.isdigit()`, f-strings with alignment and formatting (`:.2f`, `:<20`, `:^40`)
- Lists: `append()`, `len()`, `sum()`, `max()`, `min()`, `sorted()`, indexing, `zip()`
- Control flow: `while True` input loops, `for` loops, `if / elif / else`
- Error handling: `try / except ValueError`

## How to Run
Requires Python 3.8 or later.
```bash
git clone https://github.com/<your-username>/python-functions-lists-assessment.git
cd python-functions-lists-assessment
python result_card_generator.py
python class_marks_analyzer.py
```

## Sample Input and Output

### Program 1
```
Enter student name:   ayesha   khan
Enter roll number: 2024015
Enter name of subject 1: Math        -> marks 95
Enter name of subject 2: English     -> marks 88
Enter name of subject 3: Physics     -> marks 91
Enter name of subject 4: Chemistry   -> marks 79
Enter name of subject 5: Urdu        -> marks 92
```
```
========================================
          STUDENT RESULT CARD
========================================
Name        : Ayesha Khan
Roll Number : 2024015
----------------------------------------
Math                      95.0 / 100
English                   88.0 / 100
Physics                   91.0 / 100
Chemistry                 79.0 / 100
Urdu                      92.0 / 100
----------------------------------------
Total       : 445.0 / 500
Percentage  : 89.00%
Grade       : A
Result      : Pass
========================================
```

### Program 2
Input: 5 students: Ali 80, Zara 92.5, Hina 45, Omar 92.5, Sana 30
```
========== CLASS REPORT ==========
Students        : 5
Class average   : 68.00
Highest mark    : 92.5 by Zara, Omar
Lowest mark     : 30.0 by Sana
Passed (>= 50) : 3
Failed (< 50)  : 2
Above average   : Ali, Zara, Omar

Marks (highest to lowest):
  1. Zara            92.5
  2. Omar            92.5
  3. Ali             80.0
  4. Hina            45.0
  5. Sana            30.0
```

## Unit Cases and Test Cases with Results

### Program 1: Result Card Generator
| # | Test case | Input | Expected | Actual | Result |
|---|-----------|-------|----------|--------|--------|
| 1 | Name cleaning | `  ayesha   khan ` | `Ayesha Khan` | `Ayesha Khan` | Pass |
| 2 | Invalid roll number | `abc`, `12x`, then `77` | Re-asks twice, accepts `77` | As expected | Pass |
| 3 | Marks above 100 | `150` | Error, re-ask | "Marks must be between 0 and 100." | Pass |
| 4 | Negative marks | `-5` | Error, re-ask | "Marks must be between 0 and 100." | Pass |
| 5 | Non-numeric marks | `xyz` | Error, re-ask | "Please enter a number, not text." | Pass |
| 6 | High percentage, all subjects 40+ | 95, 88, 91, 79, 92 | 89.00%, Grade A, Pass | 89.00%, A, Pass | Pass |
| 7 | One subject below 40 | 90, 95, 95, 38, 99 | 83.40%, Grade A, **Fail** | 83.40%, A, Fail | Pass |
| 8 | Low percentage | 45, 50, 55, 52, 60 | 52.40%, Grade D, Pass | 52.40%, D, Pass | Pass |
| 9 | `get_grade(90)` / `(89.99)` / `(50)` / `(49.99)` | n/a | A+ / A / D / Fail | A+ / A / D / Fail | Pass |

### Program 2: Class Marks Analyzer
| # | Test case | Input | Expected | Actual | Result |
|---|-----------|-------|----------|--------|--------|
| 1 | Invalid student count | `0`, `abc`, then `5` | Re-asks twice, accepts 5 | As expected | Pass |
| 2 | Mark above 100 | `105` | Error, re-ask | "Marks must be between 0 and 100." | Pass |
| 3 | Non-numeric mark | `xx` | Error, re-ask | "Please enter a number, not text." | Pass |
| 4 | Average | 80, 92.5, 45, 92.5, 30 | 68.00 | 68.00 | Pass |
| 5 | Highest with a tie | Zara and Omar both 92.5 | Both names shown | `Zara, Omar` | Pass |
| 6 | Lowest | 30 | Sana | Sana | Pass |
| 7 | Pass / fail count | threshold 50 | 3 passed, 2 failed | 3 passed, 2 failed | Pass |
| 8 | Above average | average 68 | Ali, Zara, Omar | Ali, Zara, Omar | Pass |
| 9 | Sorted order | n/a | 92.5, 92.5, 80, 45, 30 | 92.5, 92.5, 80, 45, 30 | Pass |

## Author Details
- **Name:** <Aqsa Almas>
- **Git UserName:** <AqsaAlmas>
- **Email:** <aqsaalmas24@gmail.com>