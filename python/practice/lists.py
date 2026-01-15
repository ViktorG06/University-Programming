# import random

# #testlist = [-1,-3,4,0,14,7]
# #print(testlist[-4]) #броенето почва от 0, а отрицателното число почва броенето наобратно
# #print(testlist[:4])
# #print(testlist[2:5])

# #if 4 in testlist:
# #print("The number 4 is in the list")

# fruit = ['banana', 'apple', 'strawberry', 'tomato', 'mango', 'cherry']
# print(fruit)
# print(f'This list is {len(fruit)} elements long')

# fruit.append('appricot')
# print(fruit)
# print(f'This list is now {len(fruit)} elements long')

# fruit[1:3] = ['watermelon','honeydew']
# print(fruit)
# print("The list now has different fruits!")

# fruit.remove('mango')
# print(fruit)
# print("The mango is gone!")

# numlist = [-1,4,15,3,-7,5] #точно име/стойност на елемента
# print(numlist)

# numlist.pop(1) #позиция на елемента
# print(numlist)

# del numlist[3]
# print(numlist)

# # del numlist
# # print(numlist)

# numlist.clear()
# print(numlist)

#-----------------------------------------------------------

#list loops

# thislist = ['apple','banana','cherry','mango','grapes']
# # for x in thislist:
# #     print(x)

# # for i in range(len(thislist)):
# #     print(thislist[i])

# #вършат едно и също нещо, но второто ги принтира съгласно индексният им номер 

# i = 0
# while i < len(thislist): #ползване на while loop
#     print(thislist[i], i)
#     i += 1

# #кратък for loop
# [print(x) for x in thislist]

#---------------------------------------------------------------

#List comprehension

#! list = [expression for value in range if condition]


# fruits = ["apple", "banana", "cherry", "kiwi", "apple", "mango"]
# newlist = [x for x in fruits if "a" in x] #опростена версия на if списък, с който правим нов списък,
#                                           #съдържащ само плодове, които имат „а“ в тях
# print
# print(f"New list: {newlist}")

# newlist = [x for x in fruits if x != "apple"]
# print(newlist)
# apples = [x for x in fruits if x == "apple"]

# double = [x * 2 for x in range(1,11)]
# triples = [y * 3 for y in range(1,11)]
# squares = [z * z for z in range(1,11)]

# print(double)
# print(triples)
# print(squares)

# fruits = ["apple","orange","banana","coconut"]

# fruits = [fruit.upper() for fruit in fruits]
# print(fruits)

# fruit_chars = [fruit[0] for fruit in fruits]
# print(fruit_chars)

#CONDITIONS:
# numbers = [1,-2,3,-4,5,-6,8,-7]
# positive = [x for x in numbers if x > 0]
# negative = [y for y in numbers if y < 0]
# even_nums = [z for z in numbers if z % 2 == 0]
# odd_nums = [z for z in numbers if z % 2 == 1]
# print(positive)
# print(negative)
# print(even_nums)
# print(odd_nums)

grades =[85, 42, 79, 90, 56, 61, 30]
print(grades)
passing_grades = [grade for grade in grades if grade >=60]
print(passing_grades)