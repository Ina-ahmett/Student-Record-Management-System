from student import Student
from manager import StudentManager

manager = StudentManager()

manager.load_from_file()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        student_id = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")

        student = Student(student_id, name, age, course)

        manager.add_student(student)

        manager.save_to_file()

    elif choice == "2":

        manager.view_students()

    elif choice == "3":

        student_id = int(input("Enter Student ID to search: "))

        student = manager.search_student(student_id)

        if student:
            student.display_info()

        else:
            print("Student not found.")

    elif choice == "4":

        student_id = int(input("Enter Student ID to update: "))

        new_name = input("Enter New Name: ")
        new_age = int(input("Enter New Age: "))
        new_course = input("Enter New Course: ")

        manager.update_student(
            student_id,
            new_name,
            new_age,
            new_course
        )

        manager.save_to_file()

    elif choice == "5":

        student_id = int(input("Enter Student ID to delete: "))

        manager.delete_student(student_id)

        manager.save_to_file()

    elif choice == "6":

        print("Exiting program thank you for using the Student Management System.")
        break

    else:
        print("Invalid choice.")