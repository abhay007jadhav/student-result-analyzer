"""Student Result Analyzer - a small command-line project.

Add students with subject marks, calculate percentage and grade,
find the class topper, view subject averages, and save or load
the data as JSON.
"""

import json
import os

DATA_FILE = "students.json"
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]

SAMPLE_STUDENTS = [
    {"name": "Aarav Patil", "roll": 1, "marks": {"Maths": 92, "Physics": 88, "Chemistry": 85, "English": 90, "Computer Science": 95}},
    {"name": "Sneha Deshmukh", "roll": 2, "marks": {"Maths": 78, "Physics": 82, "Chemistry": 80, "English": 88, "Computer Science": 84}},
    {"name": "Rohan Shinde", "roll": 3, "marks": {"Maths": 65, "Physics": 60, "Chemistry": 70, "English": 72, "Computer Science": 68}},
    {"name": "Priya Nair", "roll": 4, "marks": {"Maths": 96, "Physics": 94, "Chemistry": 91, "English": 93, "Computer Science": 98}},
]


def percentage(student):
    marks = list(student["marks"].values())
    return sum(marks) / len(marks) if marks else 0


def grade(pct):
    if pct >= 90:
        return "A+"
    if pct >= 80:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 50:
        return "D"
    if pct >= 40:
        return "E"
    return "F"


def show_students(students):
    if not students:
        print("No students yet. Add one from the menu.")
        return
    print("\nRoll  Name                 Total  Percentage  Grade")
    print("-" * 55)
    for student in students:
        total = sum(student["marks"].values())
        pct = percentage(student)
        print(f"{student['roll']:<6}{student['name']:<21}{total:<7}{pct:<12.2f}{grade(pct)}")


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        roll = int(input("Roll number: "))
    except ValueError:
        print("Roll number must be a whole number.")
        return
    if any(s["roll"] == roll for s in students):
        print("A student with this roll number already exists.")
        return
    marks = {}
    for subject in SUBJECTS:
        while True:
            try:
                mark = float(input(f"Marks in {subject} (0-100): "))
            except ValueError:
                print("Please enter a number.")
                continue
            if 0 <= mark <= 100:
                marks[subject] = mark
                break
            print("Marks must be between 0 and 100.")
    students.append({"name": name, "roll": roll, "marks": marks})
    print(f"Added {name}.")


def class_topper(students):
    if not students:
        print("No students yet.")
        return
    topper = max(students, key=percentage)
    pct = percentage(topper)
    print(f"\nClass topper: {topper['name']} (Roll {topper['roll']})")
    print(f"Percentage: {pct:.2f}%  Grade: {grade(pct)}")


def subject_averages(students):
    if not students:
        print("No students yet.")
        return
    print("\nSubject averages:")
    for subject in SUBJECTS:
        values = [s["marks"][subject] for s in students if subject in s["marks"]]
        if values:
            print(f"  {subject:<18} {sum(values) / len(values):.2f}")


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)
    print(f"Saved {len(students)} student(s) to {DATA_FILE}.")


def load_students():
    if not os.path.exists(DATA_FILE):
        print("No saved file found. Starting with sample data.")
        return [dict(s, marks=dict(s["marks"])) for s in SAMPLE_STUDENTS]
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)
        print(f"Loaded {len(students)} student(s) from {DATA_FILE}.")
        return students
    except (json.JSONDecodeError, OSError):
        print("Could not read the saved file. Starting with sample data.")
        return [dict(s, marks=dict(s["marks"])) for s in SAMPLE_STUDENTS]


def main():
    students = load_students()
    while True:
        print("\n--- Student Result Analyzer ---")
        print("1. Add student")
        print("2. View all students")
        print("3. Class topper")
        print("4. Subject averages")
        print("5. Save to JSON")
        print("6. Load from JSON")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            class_topper(students)
        elif choice == "4":
            subject_averages(students)
        elif choice == "5":
            save_students(students)
        elif choice == "6":
            students = load_students()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
