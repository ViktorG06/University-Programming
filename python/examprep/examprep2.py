#zad 1
import random

numList = []
evenSum = 0
hundUnevenCount = 0
posEvenMult = 1
secList = []

while True:
    try:
        n = int(input("Input number between 15 and 25: "))
        if n > 15 and n < 25:
            for i in range(n):
                numList.append(random.randint(-500,500))
            break
        else:
            print("Number must be between 15 and 25!")
            continue
    except ValueError:
        print("Input must be an integer")

for index in range(len(numList)):
    if index % 2 == 0:
        evenSum += numList[index]

for num in numList:
    hundDigit = num // 100 % 10
    if hundDigit % 2 == 1:
        hundUnevenCount += 1
    
    if num > 0 and num % 2 == 0:
        posEvenMult *= num

    if num > n or num < (-n):
        secList.append(num) 

minMaxSec = max(secList) - min(secList)

negUnCountSec = 0
for n in secList:
    if n < 0 and n % 2 == 1:
        print(n)
        negUnCountSec += 1
print(negUnCountSec)

secList.remove(min(secList))

#zad2
class Student:
    def __init__(self,faculty_number,name,grade,year):
        self.faculty_number = faculty_number
        self.name = name
        self.grade = grade
        self.year = year

    def display_info(self):
        print(self.faculty_number,self.name,self.grade,self.year)

viktor = Student(23,"Viktor",5.60,12)
ivan = Student(44, "Ivan", 4.5, 11)
svet = Student(80, "Svet", 6,9)
maria = Student(54, "Maria", 6,12)
ana = Student(7,"Ana",3,10)

learners = [viktor, ivan, svet, maria, ana]

def sort_by_grade():    
    learners = learners.sort(key=lambda s: s.grade, reverse = True)
    for s in learners:
        s.display_info()

def list_by_year(year):
    for s in learners:
        if s.year == year:
            s.display_info()

def best_student():
    best = max(learners, key=lambda s: s.grade)
    best.display_info()

def excellent_students():
    excellent_list = []
    for s in learners:
        if s.grade >= 5.50:
            excellent_list.append(s)
    return excellent_list

