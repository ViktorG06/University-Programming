#zad 1
# import random

# nList = []
# unevenNums = 0
# tensThree = 0
# evenNegative = 1
# unevencount = 0 
# while True:
#     try:
#         n = int(input())
#         if n > 20 and n < 30:
#             for i in range(0,n):
#                 nList.append(random.randint(-1000,1000))
#             break
#         else:
#             print("Please enter a number between 20 and 30!")
#             continue
#     except ValueError:
#         print("Input must be an integer!")

# for index in range(len(nList)):
#     if index % 2 == 1:
#         unevenNums += nList[index]

#     tensDigit = abs(index) // 10 % 10
#     if tensDigit % 3 == 0:
#         tensThree += 1

#     if index < 0 and index % 2 == 0:
#         evenNegative *= index

# secondList = []
# for i in nList:
#     if i > n or i < (-n):
#         secondList.append(i)

# for i in secondList:
#     if i % 2 == 1:
#         print(i)
#         unevenCount += 1    
# print(unevenCount)    
# minMaxDifference = max(secondList) - min(secondList)

# secondList.remove(min(secondList))

#Zad 2
class Car():
    def __init__(self,car_brand,car_model,car_price,car_color,manifacture_year):
        self.car_brand = car_brand
        self.car_model = car_model
        self.car_price = car_price
        self.car_color = car_color
        self.manifacture_year = manifacture_year

    def display_info(self):
        print(self.car_brand, self.car_model, self.car_price, self.car_color, self.manifacture_year)

passat10 = Car("VW", "Passat", 10000, "black", 2010)
astra05 = Car("Opel", "Astra", 7000, "grey",2005)
corolla22 = Car("Toyota", "Corolla", 18500, "black", 2022)
golf22 = Car("VW", "Golf", 15700, "blue", 2022)

cars = [passat10,astra05,corolla22,golf22]

def sort_price():
    print(cars.sort(Car.car_price, reverse=True))

def list_by_brand(brand):
    brand = str(input())
    brand_list = []
    for c in cars:
        if c.car_brand == brand:
            brand_list.append(c)
    print(brand_list)

def search_color(color):
    color = str(input())
    color_list = []
    for c in cars:
        if c.car_color == color:
            color_list.append(c)
    print(color_list.max(Car.car_price))

def newest_car():
    year_search = str(input())
    years_search_list = []
    for c in cars:
        if Car.manifacture_year == year_search:
            years_search_list.append(c)
    print(years_search_list)