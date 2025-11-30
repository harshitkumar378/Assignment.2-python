# -----------------------------------------------------------
# Name: Harshit Kumar
# Date: 30 Nov 2025
# Project: GradeBook Analyzer
# -----------------------------------------------------------

import csv
import statistics

# ------------------------------
# Task 1: Welcome + Menu
# ------------------------------

def print_menu():
    print("\n====== GradeBook Analyzer ======")
    print("1. Enter student data manually")
    print("2. Load student data from CSV")
    print("3. Exit")
    print("================================")


# ------------------------------
# Task 2: Data Entry & CSV Import
# ------------------------------

def manual_input():
    marks = {}
    n = int(input("Enter number of students: "))
    for _ in range(n):
        name = input("Enter student name: ")
        score = float(input("Enter marks: "))
        marks[name] = score
    return marks


def load_csv():
    file_path = input("Enter CSV file path (e.g., students.csv): ")
    marks = {}
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                name, score = row[0], float(row[1])
                marks[name] = score
        print("CSV loaded successfully.")
    except Exception as e:
        print("Error loading CSV:", e)
    return marks


# ------------------------------
# Task 3: Statistical Functions
# ------------------------------

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())


# ------------------------------
# Task 4: Grade Assignment
# ------------------------------

def assign_grades(marks_dict):
    grades = {}
    for name, mark in marks_dict.items():
        if mark >= 90:
            grades[name] = "A"
        elif mark >= 80:
            grades[name] = "B"
        elif mark >= 70:
            grades[name] = "C"
        elif mark >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades


def grade_distribution(grades):
    dist = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for g in grades.values():
        dist[g] += 1
    return dist


# ------------------------------
# Task 5: Pass/Fail Using List Comprehension
# ------------------------------

def pass_fail_lists(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed


# ------------------------------
# Task 6: Display Results + Loop
# ------------------------------

def print_table(marks, grades):
    print("\nName\t\tMarks\tGrade")
    print("-" * 40)
    for name in marks:
        print(f"{name:15}{marks[name]:<10}{grades[name]}")
    print("-" * 40)


def main():
    print("Welcome to the GradeBook Analyzer!")

    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            marks = manual_input()

        elif choice == "2":
            marks = load_csv()

        elif choice == "3":
            print("Exiting GradeBook Analyzer. Goodbye!")
            break

        else:
            print("Invalid option. Try again.")
            continue

        if not marks:
            print("No data loaded.")
            continue

        # Compute statistics
        avg = calculate_average(marks)
        med = calculate_median(marks)
        max_score = find_max_score(marks)
        min_score = find_min_score(marks)

        print("\n--- Statistical Summary ---")
        print(f"Average Score: {avg:.2f}")
        print(f"Median Score:  {med:.2f}")
        print(f"Highest Score: {max_score}")
        print(f"Lowest Score:  {min_score}")

        # Grades
        grades = assign_grades(marks)
        dist = grade_distribution(grades)

        print("\n--- Grade Distribution ---")
        for grade, cnt in dist.items():
            print(f"{grade}: {cnt}")

        # Pass / Fail lists
        passed, failed = pass_fail_lists(marks)
        print("\nPassed Students:", passed)
        print("Failed Students:", failed)

        # Table
        print_table(marks, grades)

        # Repeat option
        again = input("Run another analysis? (y/n): ")
        if again.lower() != "y":
            print("Goodbye!")
            break


# Entry point
if __name__ == "__main__":
    main()
