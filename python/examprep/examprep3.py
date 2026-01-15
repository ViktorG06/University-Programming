#zad 1
import random

randList = []
while True:
    try:
        n = int(input("Input number: "))
        if n > 20 and n < 35:
            for i in range(n):
                randList.append(-1000,1000)
            break
        else:
            print("Number must be between 20 and 35!")
            continue
    except ValueError:
        print("Input must be an integer!")

unEvSum = 0
for i in range(len(randList)):
    if randList[i] % 2 == 1 and i % 2 == 0:
        unEvSum += randList[i]

tensFourCount = 0
tensDigit = 0
negUneven = 1

for i in randList:
    tensDigit = abs(i) // 10 % 10
    if tensDigit % 4 == 0:
        tensFourCount += 1

    if i < 0 and i % 2 == 1:
        negUneven *= i

secondList = []

for i in randList:
    if abs(i) > n:
        secondList.append(i)

secondListAverage = sum(secondList) / len(secondList)

count = 0
for i in secondList:
    if i > 0 and i % 2 == 0:
        print(i)
        count += 1

minPos = min([x for x in secondList if x > 0])
print(minPos)

#zad 2
class Book:
    def __init__(self, title, author, price, year):
        self.title = title
        self.author = author
        self.price = price
        self.year = year

    def display_info(self):
        print(self.title, self.author, self.price, self.year)

animalFarm = Book("Animal Farm", "George Orwell", 15, 1945)
nineteen84 = Book ("1984", "George Orwell", 23, 1948)
hungerGames = Book("Hunger Games", "Suzanne Collins", 20, 2008)
storyteller = Book("The Storyteller","Dave Grohl", 20,2023)
podIgoto = Book("Pod Igoto", "Ivan Vazov", 25, 1893)

bookList = [animalFarm,nineteen84,hungerGames,storyteller,podIgoto]

def sort_price():
    bookList.sort(key=lambda b: b.price)
    print(bookList())

def list_by_author(author):
    author_list = []
    for b in bookList:
        if b.author == author:
            author_list.append(b)
    for b in author_list:
        b.display_info()

def most_expensive_book():
    expensive = max(bookList, key=lambda b: b.price)
    expensive.display_info()

def new_books():
    newList = []
    for b in bookList:
        if b.year > 2020:
            newList.append(b)
    for b in newList:
        b.display_info() 