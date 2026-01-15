# Колекции от данни
import random


# Zad 1
# num1 = int(input("Input first number: "))
# num2 = int(input("Input second number: "))

# num1 = str(num1)
# num1.split()
# num2 = str(num2)
# num2.split()

# print(set(num1).intersection(num2))

# Zad 2
# m = int(input())
# n = int(input())
# numList = []

# for i in range(m,n+1):
#     if i % 3 == 0 and i % 4 == 0:
#         pass
#     elif i % 3 == 0 or i % 4 == 0:
#         numList.append(i)

# print(numList)

# Zad 3
# word = str(input())
# wordSplit = set(word)
# lettersLeft = wordSplit


# dictionary = {}
# for letter in wordSplit:  
#     dictionary[letter] = word.replace(letter,"",1)
# print(dictionary)

# Zad 4
# string = str(input("Enter string: "))
# distance = int(input("Enter distance: "))

# string = tuple(string)
# newTuple = []
# for letter in string:
#     if (string.index(letter)) % distance == 0:
#         newTuple.append(letter)
#     else:
#         pass
# print(tuple(newTuple))
    
# Zad 5
# length = int(input("Select list length: "))
# numList = []

# for i in range(0,length):
#     num = int(input())
#     numList.append(num)
    
# secLargNumList = []
# numList.remove(max(numList))

# secLargNumList.append(max(numList))
# secLargNumList.append(numList.index(max(numList)))
# print(secLargNumList)

# Zad 6
# firstList = []
# chetni = []
# nechetni = []

listRange = int(input("List length: "))
# for i in range(0,listRange):
#     x = random.randrange(0,21)
#     firstList.append(x)
# print(firstList)

# for i in firstList:
#     if i % 2 == 0:
#         chetni.append(i)
#     else:
#         nechetni.append(i)

# chetni.sort()
# nechetni.sort()
# nechetni.reverse()
# print(chetni)
# print(nechetni)

# print(chetni + nechetni)


# Zad 7
listLength = int(input("List length:"))
list1 = []
list2 = []
bigList = []

print("Input numbers for first list")
for i in range(listLength):
    n1 = int(input())
    list1.append(n1)

print("Input numbers for second list")
for i in range(listLength):
    n2 = int(input())
    list2.append(n2)

for i in range(listLength):
    bigList.append(list1.index(i))
    bigList.append(list2.index(i))

print(list1,list2,bigList)