
class Student():
    def __init__(self,name):
        self.name = name
        self.grades = []
        
    def add_grade(self,grade):
        self.grades.append(grade)

    def average(self):
        self.av_grade = float(self.av_grade)
        self.av_grade = sum(self.grades) / len(self.grades)
        return self.av_grade

    def get_status(self):
        if self.av_grade < 50:
            print("Needs improvement")
        elif self.av_grade >= 50 and self.av_grade < 80:
            print("Good")
        else:
            print("Excellent")

def compare_students(student1,student2):
    if student1.average() < student2.av_grade:
        print(student2)
    elif student1.av_grade > student2.av_grade:
        print(student1)
    else:
        print(student1, student2)

student1 = Student("Viktor")
student1.add_grade(60)
student1.add_grade(40)
student1.add_grade(75)
student1.add_grade(90)
student1.get_status()
student1.average()

student2 = Student("Ivan")
student2.add_grade(60)
student2.add_grade(34)
student2.add_grade(15)
student2.add_grade(80)
student2.get_status()
student2.average()

compare_students()