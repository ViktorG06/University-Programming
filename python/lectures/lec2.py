import random

#1. Списъци
#l = [1,2,3,4,5]
#print(l)

#2. Дефиниране на празен списък
#l = []
#for i in range(5):
#    x = int(input(f"{i+1}:")) #не е задължително да е цяло число
#    l.append(x) #добавяме към списъка
#
#print(l)

l = []
for i in range(5):
    l.append(random.randint(-10,10)) #добавяне на random числа в списъка
print(l)

#l = []
#sum = 0
#for i in range(len(1)): #трябва да бъде до големината да списъка.
#    sum += l[i]
#print("sum=",sum)

#sum = 0
#for x in l:
#    sum += x
#print("sum = ", sum)

#print(min(l))
#print("max = ", max(l)) 

#ll = input().split(",") #разделя ел в списъка със запетая
#print(ll)
#ll.append([1,2,3])
#print(ll)

ll = [[1,2,3],
      [11,12,13],
      [-1,-2,-3]]
print(ll) #

for x in ll: #да се принтира ред по ред
    print(x)

for x in ll:
    for y in x:
        print(y,end=" ")
    print()

print(l)
print(l[1])
print(l[-1])
# print(l{10}) IndexError: list index out of page
print(l[-5])

#slice
# 0 е първият идекс и съответно началото
print(l)
print(l[1:3]) 
print(l[1:]) #от индекс 1 до края
print(l[:4]) #от началото до индекс 4б
    #винаги работим от посока наляво надясно
print(l[-2:])
print(l[:-3]) #от началото до елемента -3
print(l[-2:-4])
print(l[-4:-2])

print(l)
l[1] = [11,12,13] #заместваме елемент с подсписък
print(l)
l += [-1,-2,-3] #към списъка l добави следния подсписък: l = l + [-1,-2,-3]
print(l)

#изтриване на елемент на списък:
del l[0]
print(l)
del l[2:4]
print(l)

del l[:] #изтрий всички елементи на списъка
l.clear #също
print(l)

#del l #изтрива се И ПРОМЕНЛИВАТА!!
#print(l) # NameError: name 'l' is not defined. Did you mean: 'll'?

l = []
for i in range(5):
    l.append(random.randint(-10,10))

l.append(1)
print(l)

print(l.count(1))
print(l.index(1))
l.insert(0,[1,1])
print(l)
l[0] += [2,2]
print(l)
#l[3] += [2,2] #дава грешка, защото се опитваме на позиция, която е цяла да добавим списък
#print(l) #TypeError: unsupported operand type(s) for +=: 'int' and 'list'


# l[0] += 14 #различен тип данни са. Index Error
l[0] += [14]
print(l)

l.remove(1)
print(l)
#l.remove(1) #ValueError: list.remove(x): x not in list
#print(l)
if 1 in l:
    l.remove(1)

print(8>>1)
print(-8>>2)
print(2>>4)
