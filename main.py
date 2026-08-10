from student import Student
from file_manager import save_student
from file_manager import display_saved_students


students = []


def add_student():

    try:

        name = input("Enter Student Name : ")

        roll = int(input("Enter Roll Number : "))

        marks = []

        for i in range(1, 4):

            mark = float(input(f"Enter Subject {i} Marks : "))

            marks.append(mark)

        student = Student(name, roll, marks)

        students.append(student)

        save_student(student)

        print("\nStudent Added Successfully.\n")

    except ValueError:

        print("\nPlease Enter Valid Numbers.\n")


def display_students():

    if len(students) == 0:

        print("\nNo Students Available.\n")

    else:

        for student in students:

            student.display()


while True:

    print("========== MENU ==========")
    print("1. Add Student")
    print("2. Display Current Students")
    print("3. Display Saved Students")
    print("4. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        add_student()

    elif choice == "2":

        display_students()

    elif choice == "3":

        display_saved_students()

    elif choice == "4":

        print("\nThank You")
        break

    else:

        print("\nInvalid Choice\n")