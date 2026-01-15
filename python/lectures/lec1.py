import random

print("Hello, Python!")
print(2+3)
print(2-3)
print(2*3)
print(2/3)
print(2//3)
print(2%3)
print(2**3)

# да се принтират в конзолата числата от 1 до 100
print()
for x in range(1, 101):
    print(x)

# da se izpishat v consolata chislata ot 10 do 100, kato se izpisva vsqko vtoro chislo
print()
for x in range (1, 101, 2):
    print(x)


# Сумиране на списък от числа
sum = 0
# sum = 0+3 = sum+3 = 3
# sum = 3+5 = sum+5 = 8

for i in range(3):
    x  = int(input(f"[{i+1}]= "))
    sum += x
print("sum = ", sum)

numbers = int(input("How many numbers you want to sum? "))
sum = 0
for i in range(numbers):
    x  = int(input(f"[{i+1}]= "))
    sum += x
print("sum = ", sum)

numbers = int(input("How many numbers do you want to use?"))
for i in range(numbers):
    x = random.randrange(-10,10)    #да се изберат произволни числа от -10 до 10
    print(x,end =" ")   #резултатите ще се изписват число до число
    sum += x
print("\nsum = ", sum)

numbers = int(input("How many numbers do you want to use?"))
mult = 1    #умножение
for i in range(numbers):
    x = random.randrange(-10,10)    #да се изберат произволни числа от -10 до 10
    print(x,end =" ")   #резултатите ще се изписват число до число
    mult *= x   # mult = mult * x
print("\nsum = ", sum, "average = ", sum/numbers)


#Търсене на сума при условие
while True:     #Докато е правилно или докато цикълът не се прекъсне
    x = int(input("x= "))
    if x == 0:
        break   #Цикълът ще продалжава, докато не въведем 0. 
    sum += x    #Сумира въведените числа и цикълът почва от начало.
print("sum=",sum)


sum = 0
is_init = False #initial element
min = 0  #minimalen element
while True:
    x = int(input("x= "))
    if x == 0:
        break
    sum += x
    if not is_init:
        min = x
        is_init = True
    if min == 0:
        min = x
    elif min > x:
        min = x
print("sum=", sum,"min = ",min)


sum = 0
is_init = False #initial element
max_even = 0  #minimalen element
while True:
    x = int(input("x= "))
    if x == 0:
        break
    if x % 2 == 0:
        if not is_init:
            max_even = x
            is_init = True
        elif max_even < x:
            max_even = x

if is_init
    print("maxe even = ", max_even)
else:
    print("No such data...")