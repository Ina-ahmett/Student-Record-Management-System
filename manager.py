import json
from student import Student


class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):

        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()


    def search_student(self, student_id):

        for student in self.students:

            if student.student_id == student_id:
                return student

        return None
    
    def delete_student(self, student_id):

        student = self.search_student(student_id)

        if student:
            self.students.remove(student)
            print("Student deleted successfully!")

        else:
            print("Student not found.")

    
    def update_student(self, student_id, new_name, new_age, new_course):

        student = self.search_student(student_id)

        if student:

            student.name = new_name
            student.age = new_age
            student.course = new_course

            print("Student updated successfully!")

        else:
            print("Student not found.")

    def save_to_file(self):

        data = []

        for student in self.students:

            student_data = {
                "student_id": student.student_id,
                "name": student.name,
                "age": student.age,
                "course": student.course
            }

            data.append(student_data)

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")

    
    
    def load_from_file(self):

        try:

            with open("data.json", "r") as file:

                data = json.load(file)

                for item in data:

                    student = Student(
                        item["student_id"],
                        item["name"],
                        item["age"],
                        item["course"]
                    )

                    self.students.append(student)

        except FileNotFoundError:
            print("No data file found.")