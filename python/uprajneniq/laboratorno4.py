# From a function's perspective:
# A parameter is the variable listed inside the parentheses in the function definition. Намира се вътре във функцията
# An argument is the actual value that is sent to the function when it is called. Подаваме го при извикването

# def my_function(name): # name is a parameter
# print("Hello", name)

# my_function("Emil") # "Emil" is an argument

# Позиционните елементи са тези, които ще се появят в реда, в който са декларирани(?)
# Return приключва хода на функцията.
# Параметър по подразбиране 

# Да се направим функция, която има quantity, item и price. 
# Тази функция искаме да връща стринг, който казва еди колко си quantity от item връща price
# result = ""
# def calculate():
#     quantity = int(input())
#     item = str(input())
#     price = float(input())
#     result = (f"{quantity} броя от {item} връща {price*quantity}")
# print(result)

# Същото, но с параметри по подразбиране


# def calculate(quantity = 3, item="apple",price=2.43):
#     a = f"{quantity} of {item} together cost {price}$"
#     return a
# print(calculate(quantity = int(input()), item="apple",price=2.43))

# Напишете програма, която намера лицето и параметъра на геометрична фигура, 
# като първо се въвежда вида на фигурата (1-квадрат, 2-правоъгълник,3-правоъгълен триъгълник)
# За пресмятане на лицето на отделните фигури да се напишат подходящите функции.




# shape = int(input("Изберете число, съответстващо на фигурата, която ще ползвате (1-Квадрат, 2-Правоъгълник, 3-Правоъгълен триъгълник)"))

# def calcSquare():
#     print(f"Периметър = {a*4}, Лице = {a*a}")
# def calcRect():
#     print(f"Периметър = {a*2 + b*2}, Лице = {a*b}")
# def calcTri():
#     print(f"Периметър = {a+b+c}, Лице = {a*b/2}")

# a = float(input("Въведете стойност за А"))

# if shape == 1:
#     calcSquare()
# elif shape == 2:
#     b = float(input("Въведете стойност за B"))
#     calcRect()
# elif shape == 3:
#     b = float(input("Въведете стойност за B"))
#     c = float(input("Въведете стойност за C"))
#     calcTri()


# Напишете потребителска функция, която проверява дали число е палиндром.
# Функцията получава като аргумент число, което е 1, ако числото е палиндром и 0, ако не е

# num = int(input())
# list = []

# def checkPalindrom():
#     for char in str(num):
#         list.append(char)

# checkPalindrom()

# if list[0] == list[len(list)-1]:
#     print(1)
# else:
#     print(0)


# Програма, която реализира калкулатор за цели числа. Действията, които извършва са + - * /
# Потр въвежда вида на операцията, после въвежда две числа и се извежда резултата на екрана
# Реaлизирайте отделни функц за отд опер

# operation = str(input("Select operation (sum, subtract, multiply, divide): "))

# def sum():
#     print(a + b)
# def sub():
#     print(a - b)
# def mult():
#     print(a * b)
# def divide():
#     print(a / b)

# if operation == "sum":
#     sum()
# elif operation == "subtract":
#     sub()
# elif operation == "multiply":
#     mult()
# elif operation == "divide":
#     divide()

# a = float(input("Input first number: "))
# b = float(input("Input second number number: "))

# На функция се подават два аргумента. Първият е списък с числа, а втория аргумент е едно число.
# Променете всички ел от спис със стойност по-голяма от даденото число на нула

numList = []
for i in range(0,6):
    temp = 0
    temp = float(input())
    numList.append(temp)
print(numList)

mainNum = float(input())
def replace():
    numList.insert(numList.index(num)+1,0)
    numList.pop(numList.index(num))

for num in numList:
    if num > mainNum:
        replace()
print(numList)