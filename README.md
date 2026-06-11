# Student Marks Manager 📚

A simple CLI application to manage student records with marks. Store, retrieve, and analyze student data with ease.

## Features

✨ **Core Features:**
- ➕ **Add Student** - Register new students with roll number and marks
- 📋 **List Students** - View all students in a formatted table
- 🏆 **Show Topper** - Display the student with the highest marks
- ✏️ **Update Marks** - Modify marks for existing students
- ❌ **Delete Student** - Remove student records
- 💾 **Save to CSV** - Export data to CSV file
- 📂 **Load from CSV** - Import data from CSV file

## Requirements

- Python 3.6+
- No external dependencies required (uses only Python standard library)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/student-marks-manager.git
cd student-marks-manager
```

2. No dependencies to install!

## Usage

Run the application:
```bash
python student_marks_manager.py
```

### Menu Options

```
1. Add Student        - Register a new student
2. List All Students  - View all registered students
3. Show Topper        - Display the topper (highest marks)
4. Update Marks       - Update marks for a student
5. Delete Student     - Remove a student record
6. Save to CSV        - Save data to students.csv
7. Load from CSV      - Load data from students.csv
8. Exit               - Exit the application
```

### Example Usage

```
📚 STUDENT MARKS MANAGER 📚
============================================================
1. Add Student
2. List All Students
3. Show Topper
4. Update Marks
5. Delete Student
6. Save to CSV
7. Load from CSV
8. Exit
============================================================
Enter your choice (1-8): 1

--- Add Student ---
Enter student name: Alice Johnson
Enter roll number: 101
Enter marks (0-100): 92
✓ Added student: Alice Johnson (Roll: 101, Marks: 92)
```

## Data Storage

Student records are stored in `students.csv` with the following format:
```csv
name,roll_no,marks
Alice Johnson,101,92
Bob Smith,102,85
Charlie Brown,103,88
```

## Project Structure

```
student-marks-manager/
├── student_marks_manager.py   # Main application
├── students.csv               # Data file (auto-created)
├── README.md                  # This file
├── .gitignore                 # Git ignore rules
└── requirements.txt           # Python dependencies
```

## Features Details

### Add Student
- Enter student name, roll number, and marks (0-100)
- Validates input and prevents duplicate roll numbers
- Provides feedback on success/failure

### List Students
- Displays all students in a formatted table
- Sorted alphabetically by name
- Shows total student count

### Show Topper
- Displays the student with the highest marks
- Shows name, roll number, and marks
- Simple trophy indicator 🏆

### Update Marks
- Modify marks for an existing student
- Shows old and new marks in feedback

### Delete Student
- Remove student records by roll number
- Confirmation message provided

### Save/Load CSV
- Automatic saving to `students.csv`
- Load existing data on startup
- Supports data portability

## Error Handling

The application includes validation for:
- ✓ Empty student names
- ✓ Missing roll numbers
- ✓ Invalid marks (non-numeric or out of range)
- ✓ Duplicate roll numbers
- ✓ File I/O operations

## License

MIT License - Feel free to use this project for educational purposes.

## Author

Created as a mini project for student record management.

## Contributing

Contributions are welcome! Feel free to fork, modify, and submit pull requests.
