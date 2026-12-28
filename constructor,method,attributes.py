class student:
    def __init__(self,roll_no,name,marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
    def grade(self):
        if self.marks >= 90:
            return "a"
        elif self.marks >=75:
            return "b"
        elif self.marks >=50:
            return "c"
        return "d"
    def display_info(self):
        print(f"roll.no: {self.roll_no} | name: {self.name} | marks: {self.marks} | grade: {self.grade()}")

students_list = []

students_list.append(student(101, "aarav", 88))
students_list.append(student(102, "bob", 50))

for s in students_list:
    s.display_info()