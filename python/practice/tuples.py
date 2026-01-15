# Тюпълите/кортежтие спазват следния синтаксис
# TupleName = (1,2,3,4) 

# Tuple items are ordered, unchangeable, and allow duplicate values.
# Tuple items are indexed, the first item has index [0], the second item has index [1] etc.
# When we say that tuples are ordered, it means that the items have a defined order, and that order will not change.

thistuple = ('apple','banana','cherry')
print(thistuple, type(thistuple))

# duplicates are allowed
fruittuple = ('apple','banana','cherry','apple','mango')
print(fruittuple)
print(len(fruittuple))

# single item tuples exist
oneTuple = ('apple',) #запетайката казва на компютъра, че това е всъщност тупюл, а не единична стойност
print(oneTuple, type(oneTuple))
notTuple = ('apple') 
print(notTuple, type(notTuple))

# tuples can contain all types of data - even multiple types at once
mixedtuple = (1, 3.14, 'apple', 43, 'cherry', 'mango', 13.37)
print(mixedtuple, type(mixedtuple))

# constructing a tuple
mytuple = tuple((1,2,3,4))  # обърни внимание на двойните скоби! 
                            # външните са функционални, а вътрешните задават стойността на самия тюпъл
print(mytuple, type(mytuple))

# Проверка дали конкретен елемент е в тюпъл
if 'apple' in mixedtuple:
    print("Yes, there is an apple in mixedtuple")

# range of indexes
mixedtuple = (1, 3.14, 'apple', 43, 'cherry', 'mango', 13.37)
print(mixedtuple[2:6]) # Принтира от третия до шестия елемент
print(mixedtuple[:5])
print(mixedtuple[1:])
# ! - БРОЕНЕТО НА ЕЛЕМЕНТИТЕ ЗАПОЧВА ОТ 0 - ! 

# Макар и да са имютабъл, пак има начини да се добавят елементи в тюпъли
# 1 - Превръщаме тюпъла в списък, добавяме елементите и го превръщаме пак в тюпъл
mixedtuple = (1, 3.14, 'apple', 43, 'cherry', 'mango', 13.37)
y = list(mixedtuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)

# 2 - събираме два тюпъла
secTuple = (2, 6, "Ivan")
thistuple += secTuple
print(thistuple)

# Премахване на елементи
# 1 - със списък
mixedtuple = (1, 3.14, 'apple', 43, 'cherry', 'mango', 13.37)
y = list(mixedtuple)
y.remove("apple")
mixedtuple = tuple(y)
print(mixedtuple)

# 2 - изтриване на целия тюпъл
del thistuple
# print(thistuple) <- Дава грешка, защото тюпълът се изтрива напълно

# TUPLE UNPACKING
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits # Задава се стойност на елементите (apple == green)
print(green)
print(yellow)
print(red)

# If the number of variables is less than the number of values, 
# you can add an * to the variable name and the values will be assigned to the variable as a list:
fruits = ("apple", "banana", "cherry", "raspberry", "pomegranate")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)

exotic = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = exotic
print(green)
print(tropic)
print(red)

# JOINING TUPLES
AllFruits = fruits + exotic
print(AllFruits)