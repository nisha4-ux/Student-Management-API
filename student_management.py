
# Student Management System

students = []


# Get valid integer input
def get_valid_integer(message, minimum, maximum):
    while True:
        try:
            value = int(input(message))

            if minimum <= value <= maximum:
                return value

            print(f"Please enter a number between {minimum} and {maximum}.")

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Get non-empty text input
def get_valid_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty!")


# Add a new student
def add_student():
    print("\n--- Add Student ---")

    student_id = get_valid_integer("Enter Student ID: ", 1, 999999)

    # Check whether ID already exists
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = get_valid_text("Enter Student Name: ")
    age = get_valid_integer("Enter Age: ", 1, 120)
    course = get_valid_text("Enter Course: ")
    marks = get_valid_integer("Enter Marks (0-100): ", 0, 100)

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(student)

    print("Student added successfully!")


# View all students
def view_students():
    print("\n--- All Students ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("-------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])


# Search student by ID
def search_student():
    print("\n--- Search Student ---")

    student_id = get_valid_integer("Enter Student ID: ", 1, 999999)

    for student in students:
        if student["id"] == student_id:
            print("Student Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


# Update student details
def update_student():
    print("\n--- Update Student ---")

    student_id = get_valid_integer("Enter Student ID: ", 1, 999999)

    for student in students:
        if student["id"] == student_id:

            print("Student found!")
            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Course")
            print("4. Update Marks")

            choice = input("Choose what to update: ").strip()

            if choice == "1":
                student["name"] = get_valid_text("Enter new name: ")

            elif choice == "2":
                student["age"] = get_valid_integer(
                    "Enter new age: ", 1, 120
                )

            elif choice == "3":
                student["course"] = get_valid_text("Enter new course: ")

            elif choice == "4":
                student["marks"] = get_valid_integer(
                    "Enter new marks (0-100): ", 0, 100
                )

            else:
                print("Invalid choice!")
                return

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student():
    print("\n--- Delete Student ---")

    student_id = get_valid_integer("Enter Student ID: ", 1, 999999)

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main menu
def main():
    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


# Start the application
if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
