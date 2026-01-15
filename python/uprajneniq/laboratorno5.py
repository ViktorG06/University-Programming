# # КЛАСОВЕ И ОБЕКТИ

# # Създаване на клас
# class MyClass:
# # Метод за конструктор
# # __init__()
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age

# obj = MyClass
# del obj.age


# class Person:
#     def greeting(self): # Пишем self, защото първият аргумент винаги ще бъде обекта, кйм който ще се насочи
#         print("Hey, I am Viktor")  

#     def sayMyAge(self): 
#         print("I am 19 years old")
        
# class Student(Person):
#     def greeting(self):
#         print("Hello, I am a student and my name is Viktor")
#     def sayMyCity(self):
#         print("I am from Tutrakan")

# p = Person()
# s = Student()

# p.greeting() # Hey, I am Viktor
# p.sayMyAge()

# s.greeting() # Hello, I am a student and my name is Viktor
# s.sayMyCity()
# self is a reference to the current object (instance) that the method is being called on.



# class car:
#     def __init__(self,brand,year):
#         self.brand = brand
#         self.year = year

# my_car = car("Toyota",2015) # object
# print(my_car.brand) # Достъпване до конкретен атрибут. Ще се принтира Toyota
# print(my_car.year) # 2015


class Person:
    def __init__(self,name,lname,age,nationality):
        self.name = name
        self.lname = lname
        self.age = age
        self.nationality = nationality
        
    def introduce(self):
        print(f"Hello, my name is {self.name} {self.lname}, and I am {self.age} years old.")
        print(f"I am {self.nationality}")
    #Метод който да принтира имената и националността на съотв лице 
    # обект от инстанции на класа. да се извиква към тях метода принт

class Student(Person):
    def __init__(self,name,lname,age,nationality,university,yearsOfStudy):
        self.university = university
        self.yearsOfStudy = yearsOfStudy
        super().__init__(name,lname,age,nationality)

    def introduce(self):
        print(f"Hello, I am a student. My name is {self.name} {self.lname} and I'm {self.age} years old")
    def uniAndYears(self):
        print(f"I study at {self.university}, where I've been studying for {self.yearsOfStudy} year(s).")
    def oneMoreYear(self):
        self.yearsOfStudy += 1
        print(f"Next year I'll have been studying for {self.yearsOfStudy} years.")
    def differentUni(self):
        self.university = str(input("Select a different university: "))
        print(f"I was thinking of studying at {self.university}")
# дефинираме метода принт, така че да се отпечатват двете полета университет и време нa обуч
# искаме да създадем инстанции на новия клас и за тях да създадем метода принт

p = Person(name="Viktor", lname="Goranov" ,age=19, nationality="Bulgarian")
s = Student(name="Viktor", lname="Goranov" ,age=19, nationality="Bulgarian",university="TU - Sofia",yearsOfStudy=1)

p.introduce()
s.introduce()
s.uniAndYears()
s.oneMoreYear()
s.differentUni()
#Искаме да добавим метод за повишаване на годината - В класа Student да добавим метод, който да увеличава yearofstudy
# В Student да има метод за промяна на университета