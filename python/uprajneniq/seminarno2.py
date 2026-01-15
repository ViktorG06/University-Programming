# zad 1
# print("Задача 1")
# m = int(input())
# n = int(input())

# for i in range(m, n+1):
#     if i % 3 == 0 and i % 4 == 0:
#         print(i)

# zad 2
# print("Задача 2")
# for i in range(7,70):
#     if i % 3 == 0:
#         print(i)

# zad 3
# print("Задача 3")
# num = int(input())
# if num % 5 == 0:
#     print("Единиците се делят на 5.")
# if num % 20 == 0:
#     print("Цифрата на десетиците е четно число.")

# zad 4
# print("Задача 4")
# sum = 0 
# for i in range (1,51):
#     if i % 2 == 0 and i % 3 == 0:
#         sum += 0
#     elif i % 2 == 0 or i % 3 ==0:
#         sum += i
# print(sum)

# zad 5
# print("Задача 5")
# n = int(input("import number: "))
# minNum = 0
# maxNum = 0
# for i in range(1,n+1):
#     number = int(input())
#     if i == 1:
#         minNum = number
#     if number < minNum:
#         minNum = number
#     elif number > maxNum:
#         maxNum = number
# print(minNum)
# print(maxNum)

# zad 6
# print("Задача 6")
# figure = str(input("Select figure (square, rectangle, triangle): "))

# if figure == "square":
#     a = float(input())
#     perimeter = 4 * a
#     face = a * a
# elif figure == "rectangle":
#     a = float(input())
#     b = float(input())
#     perimeter = 2 * (a + b)
#     face = a * b
# elif figure == "triangle":
#     a = float(input())
#     b = float(input()) 
#     c = float(input()) 
#     perimeter = a + b + c
#     face = a * b / 2
# print(f"Perimeter = {perimeter}")
# print(f"Face = {face}")

# zad 7
# print("Задача 7")
# uspeh = float(input("Вашият успех е: "))
# maxStip = float(input("Максималната стипендия е: "))
# stip = float(0)
#
# if uspeh < 4.50:
#     print("Не получавате стипендия")
# elif uspeh >= 4.50 and uspeh < 5:
#     stip = maxStip * 0.5
#     print(f"Вашата стипендия е {stip}")
# elif uspeh >= 5 and uspeh < 5.5:
#     stip = maxStip * 0.7
#     print(f"Вашата стипендия е {stip}")
# elif uspeh >= 5.5 and uspeh <= 6:
#     stip = maxStip
#     print(f"Вашата стипендия е {stip}")
# else:
#     print("Грешка")

# zad 8
# print("Задача 8")
# gender = str(input("Въведете пол: "))
#
# bank = 0
# chest_size = 0
# if gender == "мъж":
#     bank = float(input("Колко имаш в сметката, боклук? "))
# elif gender == "жена":
#     chest_size = float(input("Колко са ти големи бомбичките? "))
#
# if bank >= 250000 or chest_size >= 100:
#     print("Подходящ кандидат.")
# else:
#     print("Неподходящ кандидат.")

#zad 9
# print("Задача 9")
# today = int(input("Ден от седмицата: "))
# days = int(input("Дни: "))
#
# other_day = (today + days) % 7
# if other_day == 1:
#     print("Понеделник")
# elif other_day == 2:
#     print("Вторник")
# elif other_day == 3:
#     print("Сряда")
# elif other_day == 4:
#     print("Четвъртък")
# elif other_day == 5:
#     print("Петък")
# elif other_day == 6:
#     print("Събота")
# elif other_day == 0:
#     print("Неделя")

# zad 10
# print("Задача 10")
# budget = float(input("Budget: "))
# season = str(input("Season (summer, winter): "))
# dest = str()
# money_spent = float(0)
# place = str()
#
# if budget <= 100:
#     dest = "Bulgaria"
#     if season == "summer":
#         money_spent = budget * 0.3
#         place = "camp"
#
#     elif season == "winter":
#         money_spent = budget * 0.7 
#         place = "hotel"    
#
# elif budget > 100 and budget <= 1000:
#     dest = "Balkans"
#     if season == "summer":
#         money_spent = budget * 0.4
#         place = "camp"
#
#     elif season == "winter":
#         money_spent = budget * 0.8
#         place = "hotel"    
#
# if budget <= 100:
#     dest = "Europe"
#     money_spent =  budget * 0.9
#
#     if season == "summer":
#         place = "camp"
#
#     elif season == "winter":
#         place = "hotel"    
#
# print(f"Somewhere in {dest}")
# print(f"{place} - {round(money_spent)}")

# zad 11
# print("Задача 11")
# skiers = 0
# jacket_price = 120
# helmet_price = 75
# shoes_price = 299.90
# while int(skiers) in range(0, 11):
#     skiers = int(input("Input skiers (0-10): "))
#     break
#
# person_cost = 0
# total_cost = 0 
# for i in range(1,skiers+1):
#     jacket = 0
#     helmet = 0
#     shoes = 0
#
#     while int(jacket) in range(0, 101):
#         jacket = int(input("Input jackets (0,100): "))
#         break
#     while int(helmet) in range(0, 101):
#         helmet = int(input("Input helmets (0,100): "))
#         break
#     while int(shoes) in range(0, 101):
#         shoes = int(input("Input shoes (0,100): "))
#         break
#
#     person_cost = jacket*jacket_price + helmet*helmet_price + shoes*shoes_price
#     total_cost += person_cost
#
# total_cost = total_cost * 1.2
# print(f"Money owed: {round(total_cost,2)}")

# zad 12
print("Задача 12")
floors = int(input())

for f in floors:
    if f % 2 == 0: # office
        