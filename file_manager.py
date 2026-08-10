def save_student(student):

    with open("students.txt", "a") as file:

        file.write(f"Name : {student.name}\n")
        file.write(f"Roll : {student.roll}\n")
        file.write(f"Marks : {student.marks}\n")
        file.write(f"Total : {student.calculate_total()}\n")
        file.write(f"Percentage : {student.calculate_percentage():.2f}\n")
        file.write(f"Grade : {student.calculate_grade()}\n")
        file.write("-" * 40 + "\n")


def display_saved_students():

    try:

        with open("students.txt", "r") as file:

            data = file.read()

            if data:
                print(data)
            else:
                print("No student records found.")

    except FileNotFoundError:

        print("students.txt not found.")