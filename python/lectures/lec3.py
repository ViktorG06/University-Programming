#list comprehension
import random
from collections import deque

l =[]

for i in range(10):
     l.append(random.randint(-10,10))
print(l)

# # is_init = False
# # for x in l:
# #     if x % 2 == 0: #дали Х е четно число
# #         if not is_init: #Ако числото е първо
# #             min = x
# #             is_init = True
# #         elif min > x: #Ако числото е първо
# #             mix = x
# # if is_init == True:
# #     print("min=",min)
# # else:
# #     print("No such data...")

# #-------------------------------------------------------------
# # Със list comprehension

l = [random.randint(-100,100) for i in range(10)] #Какви данни искаме да се ползват и колко да са на брой
print(l)

# # ll = [x for x in l if x%2==0] #Искам новият списък да ползва стойностите от списъка l, само ако числата са четни
# # print(ll)

# # print("min:",min(ll))

# # if len(ll) > 0:
# #     print("min:",min(ll))
# # else:
# #     print("No such data...")


# #-----------------------------------------
# # List comprehension с данни от конзолата

# # l1 = [int(input(f"{i} = ")) for i in range(3)]
# # print(l1)

# #------------------------------------------
# # First In First Out - FIFO; Опашки в програмирането
# l.append(333)
# print(l)
# l.pop(0)
# print(l)

# #------------------------------------------
# # Stack - предаваме рпараметри и връщаме резултат от функции
# # Last In First Now - LIFO

# l.append(444)
# print(l)
# print("last: ",l.pop())
# print(l)

# # deque
# dq = deque(l)
# print(dq)

# # FIFO
# dq.append(-111)
# print(dq)
# dq.popleft() #махаме елементът, който е първи
# print(dq)

# #LIFO
# dq.append(-222)
# print(dq)
# dq.pop()
#print(dq)

# tuple - непроменяема структура. Веднъж създаденa, не се променя
t = ()
t= (1,2,3,4,5)
print(type(t),t)
x1,x2,x3,x4,x5 = t
print(x1,x2,x3,x4,x5)
t1 = x1,x2,x3,x4
print(type(t1),t1)
t = (1,) #<- така системата разбира, че t е tuple
print(type(t),t)

t = 1
print(type(t),t)
t = (1)
print(type(t),t)

t = (1,2,3,4)
print(t[1])
#t[1] = 11

t = tuple(l)
print(type(l),l)
print(type(t),t)

print("count:",t.count(20))
if -1 in t:
    print(t.index(-1))

l11 = list(t)
print(l11)

# matrix
m = [[1,2,3],[4,5,6]]
print(type(m),m)
for row in m:
    for x in row:
        print(x, end=" ")
    print()

m = [[random.randint(0,100) for col in range(4)] for row in range(3)]
print(m)