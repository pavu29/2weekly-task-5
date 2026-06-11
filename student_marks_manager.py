#!/usr/bin/env python3
"""
Student Marks Manager - A CLI application to manage student records
Features: Add student, list students, show topper, save/load from CSV
"""

import csv
import os
from datetime import datetime
from pathlib import Path


class StudentMarksManager:
    def __init__(self, csv_file="students.csv"):
        self.csv_file = csv_file
        self.students = []
        self.load_from_csv()

    def load_from_csv(self):
        """Load student records from CSV file."""
        if os.path.exists(self.csv_file):
            try:
                with open(self.csv_file, 'r') as f:
                    reader = csv.DictReader(f)
                    self.students = list(reader) if reader else []
                print(f"✓ Loaded {len(self.students)} students from {self.csv_file}")
            except Exception as e:
                print(f"✗ Error loading CSV: {e}")
                self.students = []
        else:
            self.students = []

    def save_to_csv(self):
        """Save student records to CSV file."""
        if not self.students:
            print("✗ No students to save")
            return

        try:
            with open(self.csv_file, 'w', newline='') as f:
                fieldnames = ['name', 'roll_no', 'marks']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.students)
            print(f"✓ Saved {len(self.students)} students to {self.csv_file}")
        except Exception as e:
            print(f"✗ Error saving CSV: {e}")

    def add_student(self, name, roll_no, marks):
        """Add a new student record."""
        # Validate inputs
        if not name or not name.strip():
            print("✗ Student name cannot be empty")
            return False

        if not roll_no or not str(roll_no).strip():
            print("✗ Roll number cannot be empty")
            return False

        try:
            marks = float(marks)
            if marks < 0 or marks > 100:
                print("✗ Marks must be between 0 and 100")
                return False
        except ValueError:
            print("✗ Marks must be a valid number")
            return False

        # Check for duplicate roll number
        if any(s['roll_no'] == str(roll_no) for s in self.students):
            print(f"✗ Roll number {roll_no} already exists")
            return False

        self.students.append({
            'name': name.strip(),
            'roll_no': str(roll_no).strip(),
            'marks': str(marks)
        })
        print(f"✓ Added student: {name} (Roll: {roll_no}, Marks: {marks})")
        return True

    def list_students(self):
        """Display all students in a formatted table."""
        if not self.students:
            print("✗ No students found")
            return

        print("\n" + "="*60)
        print(f"{'Name':<20} {'Roll No':<15} {'Marks':<10}")
        print("="*60)
        for student in sorted(self.students, key=lambda x: x['name']):
            print(f"{student['name']:<20} {student['roll_no']:<15} {student['marks']:<10}")
        print("="*60)
        print(f"Total Students: {len(self.students)}\n")

    def show_topper(self):
        """Display the student with highest marks."""
        if not self.students:
            print("✗ No students found")
            return

        topper = max(self.students, key=lambda x: float(x['marks']))
        print("\n" + "="*60)
        print("TOPPER")
        print("="*60)
        print(f"Name:     {topper['name']}")
        print(f"Roll No:  {topper['roll_no']}")
        print(f"Marks:    {topper['marks']}")
        print("="*60 + "\n")

    def delete_student(self, roll_no):
        """Delete a student by roll number."""
        initial_count = len(self.students)
        self.students = [s for s in self.students if s['roll_no'] != str(roll_no)]
        
        if len(self.students) < initial_count:
            print(f"Student with roll number {roll_no} deleted")
            return True
        else:
            print(f" Student with roll number {roll_no} not found")
            return False

    def update_marks(self, roll_no, new_marks):
        """Update marks for a student."""
        try:
            new_marks = float(new_marks)
            if new_marks < 0 or new_marks > 100:
                print(" Marks must be between 0 and 100")
                return False
        except ValueError:
            print(" Marks must be a valid number")
            return False

        for student in self.students:
            if student['roll_no'] == str(roll_no):
                old_marks = student['marks']
                student['marks'] = str(new_marks)
                print(f"Updated marks for roll number {roll_no}: {old_marks} → {new_marks}")
                return True

        print(f" Student with roll number {roll_no} not found")
        return False


def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("STUDENT MARKS MANAGER")
    print("="*60)
    print("1. Add Student")
    print("2. List All Students")
    print("3. Show Topper")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Save to CSV")
    print("7. Load from CSV")
    print("8. Exit")
    print("="*60)


def main():
    """Main application loop."""
    manager = StudentMarksManager()

    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            print("\n--- Add Student ---")
            name = input("Enter student name: ").strip()
            roll_no = input("Enter roll number: ").strip()
            marks = input("Enter marks (0-100): ").strip()
            manager.add_student(name, roll_no, marks)

        elif choice == '2':
            manager.list_students()

        elif choice == '3':
            manager.show_topper()

        elif choice == '4':
            print("\n--- Update Marks ---")
            roll_no = input("Enter roll number: ").strip()
            new_marks = input("Enter new marks (0-100): ").strip()
            manager.update_marks(roll_no, new_marks)

        elif choice == '5':
            print("\n--- Delete Student ---")
            roll_no = input("Enter roll number: ").strip()
            manager.delete_student(roll_no)

        elif choice == '6':
            manager.save_to_csv()

        elif choice == '7':
            manager.load_from_csv()

        elif choice == '8':
            print("\n Thank you for using Student Marks Manager!")
            print("Exiting...")
            break

        else:
            print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
