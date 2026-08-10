class Student:

    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def calculate_total(self):
        return sum(self.marks)

    def calculate_percentage(self):
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 35:
            return "Pass"
        else:
            return "Fail"

    def display(self):
        print("\n========== Student Details ==========")
        print("Name       :", self.name)
        print("Roll No    :", self.roll)
        print("Marks      :", self.marks)
        print("Total      :", self.calculate_total())
        print("Percentage :", round(self.calculate_percentage(), 2))
        print("Grade      :", self.calculate_grade())
        print("=====================================\n")