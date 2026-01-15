import math
from operator import mul
from functools import reduce 

print("Hello","World",sep="#|", end=" |") # Определя как да се разделят елементите и как да приключи принтът
# Това го няма в другите езици!
# Можем да подаваме араметри по три начина - позиционно, ключово (sep="..."), комбинирано 


def func(pos1,pos2,/,mix1,mix2,*,key1,key2):
    print(pos1,pos2,mix1,mix2,key1,key2)

 # / е указание към системата, че следват ПОЗИЦИОННИ параметри; * е за КЛЮЧОВИ параметри


if __name__=="__main__":
    func(5,10,"hi","22",key1="Ivan",key2=False)
    func(5,10,mix1="h1",mix2="22",key1="abv",key2=False)
    func(5,10,"h1",mix2="22",key1="abv",key2=False)
    # func(5,pos2=10,mix1="h1",mix2="22",key1="abv",key2=False) <- Дава грешка, тъй като Pos2 е ПОЗИЦИОНЕН елемент 
    # и съответно НЕ може да се вика с ключ
    # func(5,10,mix1="h1",mix2="22","abv",key2=False) <- дава грешка, тъй като key1 e КЛЮЧОВ елемент

# По подразбиране предаването на велементи е смесено
def mixedFunc(mix1,mix2):
    print(mix1,mix2)
mixedFunc(1,mix2=22)

def keyFunc(*,mix1,mix2):
    print(mix1,mix2)
keyFunc(mix1=33,mix2=67)

def posFunc(mix1,mix2,/):
    print(mix1,mix2)
posFunc(4,"ivan")

# Разпакетиране на параметри


# Създаване на функция с промелнив брой параметри
def printlist(*args): # Аргументът е тюпъл
    print(args)
    print(*args)
    for x in args:
        print(x)

printlist(1,2,3,4,5)
printlist(1,2,3)

def mult1(list):
    return reduce(mul,list)

def mult2(list): # Съставно присвояване
    prod = 1
    for x in list:
        prod *= x
    return prod

# Сортиране на списък
list = [1,22,33,11,5]
list.sort()
print(list)
list.sort(reverse=True)
print(list)
print(sorted(list))

#Ламбда функции
pairs = [(1,"one"),(2,"two"), (3,"three"), (10,"ten"), (5,"five")]

# pairs.sort()
print(pairs)
pairs.sort(key=lambda pair: pair[1])
print(pairs)

def addToList(L:list=[],data:int=1)->None:
    L.append(data)

addToList(list)
list = addToList(1)
print(list)
list = addToList2(data=33)
print(list)
dictionary("1", "one", "2", "two")