import csv
import os

FILENAME = "students.csv"
FIELDS = ["roll_no", "name", "marks"]


def load_students():
    """Read all students from the CSV file into a list of dictionaries."""
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_students(students):
    """Write the full list of students back to the CSV file."""
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()
    roll_no = input("Enter roll number: ").strip()

    if any(s["roll_no"] == roll_no for s in students):
        print("A student with this roll number already exists.")
        return

    name = input("Enter name: ").strip()
    try:
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Invalid marks. Enter a number.")
        return

    students.append({"roll_no": roll_no, "name": name, "marks": marks})
    save_students(students)
    print("Student added and saved.")


def delete_student():
    students = load_students()
    roll_no = input("Enter roll number to delete: ").strip()

    remaining = [s for s in students if s["roll_no"] != roll_no]
    if len(remaining) == len(students):
        print("Student not found.")
    else:
        save_students(remaining)
        print("Student deleted and changes saved.")


def search_student():
    students = load_students()
    keyword = input("Enter roll number or name to search: ").strip().lower()

    found = [s for s in students
             if s["roll_no"].lower() == keyword or keyword in s["name"].lower()]

    if not found:
        print("No matching student found.")
        return
    print_table(found)


def update_student():
    students = load_students()
    roll_no = input("Enter roll number to update: ").strip()

    for s in students:
        if s["roll_no"] == roll_no:
            new_name = input(f"New name [{s['name']}]: ").strip()
            new_marks = input(f"New marks [{s['marks']}]: ").strip()
            if new_name:
                s["name"] = new_name
            if new_marks:
                try:
                    s["marks"] = float(new_marks)
                except ValueError:
                    print("Invalid marks. Marks not changed.")
            save_students(students)
            print("Student updated and saved.")
            return
    print("Student not found.")


def view_students():
    students = load_students()
    if not students:
        print("No student records found.")
        return
    print_table(students)


def print_table(students):
    print(f"\n{'Roll No':<12}{'Name':<22}{'Marks':<8}")
    print("-" * 42)
    for s in students:
        print(f"{s['roll_no']:<12}{s['name']:<22}{s['marks']:<8}")


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Delete Student")
        print("3. Search Student")
        print("4. Update Student")
        print("5. View All Students")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            delete_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            view_students()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
