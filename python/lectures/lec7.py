# Функции
# Класове, обекти и унаследяване
class MyFirstClass:
    x = 3
    def printX():
        print(MyFirstClass.x)

if __name__ == "__main__":
    MyFirstClass.printX()

class MyFirstObjectClass:
    def __init__(self): # self - референция към текущата константа; Това се нарича конструктор по подразбиране 
        self.a=0

    def __str__(self): # 1 обекто като string
        return str(self.a)
    # Returns a user-friendly string. Meant for humans. Used by print(obj).
        
    def __repr__(self): # За друга итеруема като данна
        return str
    # Returns an unambiguous, technical string that should help developers understand or recreate the object.
    # Meant for debugging. Used in the console / when inspecting objects (obj in REPL, lists of objects, etc.).

obj = MyFirstObjectClass()
print(obj.a)
print(obj)
obj.print()

# Ако нямамае селф, методът се смята за статичен и ине можем да променяме данните на класа?

class Student:
    def __init__(self,fNum = 0,name = "",avMark=0):
        self.name = name
        self.fNum = fNum
        self.avMark = avMark

    def __str__(self):
        return f"({self.fNum},{self.name},{self.avMark})"
    

# !-Записки на Мишо-!

class MyFirstClass:
    x=3
    def printx():
        print(MyFirstClass.x)
class MyFirstObjectClass:
    def __init__(self, y):
        self.y = y
    def __str__(self):
        return str(self.y)
    def __repr__(self):
        return str(self.y)
if __name__ == "__main__":
    MyFirstClass.printx()
    obj = MyFirstObjectClass(5)
    print(obj.y)
    print(obj)
    print(repr(obj))

class Person:    
    def __init__(self,fname,lname,age,nationality):
        self.firstname=fname
        self.lastname=lname
        self.Age=age
        self.Nation=nationality
    def printname(self):
        print(self.firstname, self.lastname,self.Age,self.Nation)
                
class Student(Person):
    def __init__(self, fname,lname,age,nationality, university, yearofstudy):
        super().__init__(fname,lname,age,nationality)
        self.university = university
        self.yearofstudy = yearofstudy
    def print_student(self):
        print(f'University: {self.university}, Year of study: {self.yearofstudy}')

person=Person("Gosho","Benkov",25,"Bulgarian")
person.printname()
student = Student("TU-Sofia", 2010)
student.print_student()
class Lecturer(Person):
    def __init__(self, university, experience, fname,lname,age,nationality):
        super().__init__(fname,lname,age,nationality)
        self.university = university
        self.experience = experience
    def print_lecturer(self):
        print(f"Lecturer's University: {self.university}, Experience: {self.experience}")
lecturer = Lecturer("TU-Sofia", 10)
lecturer.print_lecturer()
