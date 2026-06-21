# Student Management System

A simple Python-based Student Management System that allows users to manage student records, store marks, check results, and save data permanently using JSON files.

## Features

* Add new students
* Search students by name
* View all student records
* Update student marks
* Delete student records
* Check Pass/Fail status
* Save data automatically in JSON format
* Load existing data when the program starts

## Project Structure
  
```
student-management-system/
│
├── main.py
├── result_status.py
├── students.json
├── README.md
└── requirements.txt
```

## Requirements

* Python 3.8 or higher

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/student-management-system.git
```

2. Move into the project directory

```bash
cd student-management-system
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

## result_status.py

Create a file named `result_status.py`

```python
def calulated_marks(marks):
    if marks >= 33:
        return "PASS"
    return "FAIL"
```

## Run the Project

```bash
python main.py
```

## Menu Options

```
1. Search Student
2. Add Student
3. View All Students
4. Update Student Marks
5. Delete Student
6. Exit
```

## Data Storage

Student records are stored in:

```text
students.json
```

Example:

```json
{
    "kunj": 85,
    "rahul": 72,
    "aman": 25
}
```

## Example Output

```text
========== MENU ==========
1. Search Student
2. Add Student
3. View All Students
4. Update Student Marks
5. Delete Student
6. Exit
==========================

please enter your choose: 2
please enter student name : kunj
Please enter student marks:85

Added/Updated student 'kunj' with 85 marks.
```

## Future Improvements

* Grade calculation (A, B, C, D)
* Percentage calculation
* Student ID generation
* CSV and Excel export
* Streamlit Web Dashboard
* SQLite Database Integration

## Author

Kunj Kanojia

Python Developer | Data Analytics Enthusiast | AI Learner
