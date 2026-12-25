# Student Result Analyzer

A command-line Python project for recording student marks and analysing class results. It is a small second-year style project built around functions, dictionaries, lists, input validation and JSON file handling.

## What it does

You enter students with their roll number and marks in five subjects: Maths, Physics, Chemistry, English and Computer Science. The program calculates each student's total, percentage and grade, finds the class topper, and shows the average mark for every subject. Data can be saved to a JSON file and loaded again later.

## Features

- Add a student with subject-wise marks (validated between 0 and 100)
- Prevent duplicate roll numbers
- View all students with total, percentage and grade
- Find the class topper
- View subject-wise class averages
- Save students to `students.json` and load them back
- Starts with sample data when no saved file exists

## Tech used

- Python 3
- Built-in `json` and `os` modules only - no external libraries

## How to run

```bash
python main.py
```

Then choose an option from the menu (1-7). Use option 5 to save your data to `students.json` before exiting if you want to keep it.

## Project structure

```
student-result-analyzer/
|-- main.py       # complete program, including sample data
`-- README.md
```

## Future improvements

- Edit or delete an existing student
- Search for a student by roll number
- Export results to a CSV file
- Add a simple graphical interface
