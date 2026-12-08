
students = {}

def add_student():
    try:
        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty!")
            return

        if student_id in students:
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        age = int(input("Enter Student Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        students[student_id] = {
            "name": name,
            "age": age
        }

        print("Student added successfully!")

    except ValueError:
        print("Please enter a valid age.")


def view_students():
    if not students:
        print("No student records found!")
        return

    print("\n--- Student Details ---")

    for student_id, details in students.items():
        print("ID:", student_id)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("-------------------")


def search_student():
    student_id = input("Enter Student ID to search: ").strip()

    if student_id in students:
        print("Name:", students[student_id]["name"])
        print("Age:", students[student_id]["age"])
    else:
        print("Student not found!")


def update_student():
    student_id = input("Enter Student ID to update: ").strip()

    if student_id not in students:
        print("Student not found!")
        return

    name = input("Enter new name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        age = int(input("Enter new age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        students[student_id] = {
            "name": name,
            "age": age
        }

        print("Student updated successfully!")

    except ValueError:
        print("Please enter a valid age.")


def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully!")
    else:
        print("Student not found!")
