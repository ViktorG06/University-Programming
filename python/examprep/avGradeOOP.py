class Student():
    def __init__(self, name):
        self.name = name
        self.grades = []


    def add_grade(self,grade):
        self.grades.append(grade)

    def average_grade(self):
        average = sum(self.grades) / len(self.grades)
        return round(average,2)
        
    def is_passing(self):
        if self.average_grade() >= 3.00:
            print(True)
        else:
            print(False)
        
viktor = Student("Viktor")
viktor.add_grade(4.5)
viktor.add_grade(2)
viktor.add_grade(2)
viktor.average_grade()
viktor.is_passing()
