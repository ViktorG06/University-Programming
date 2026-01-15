import math
#a = 13
#print(a)

# num1 = float(input())
# num2 = float(input())
# print(f"Sum = {num1+num2}")

# a = 3
# b = 4
# s = "hey"
# print(f'I am {a} years old almost {b} and i say {s}')

# text = "I am {age1} years old almost {age2} and i say {word}"
# print(text.format(age1 = 3, age2 = 4, word = "hey"))

#Търсим лицето на трапец, като го закръгляме до втория знак след десетичната запетая
# a = float(input())
# b = float(input())
# h = float(input())

# face = (a + b) / 2 * h
# print(round(face, 2))

#Намерете програма, която отчита от конзолата число r и пресмята и отпечатва лицето и периметъра на октръжност.
#Принтирайте резултата, като го закръглите до 3тия знак след десетичната запетая

# r = float(input())

# perimeter = 2 * math.pi * r
# print(f"The circumfrence of the circle is {round(perimeter,3)}")

# face = math.pi * r ** 2
# print(f"The face of the circle is {round(face,3)}")

#Програма, която да подкани потребителя броя на часовете и тарифата за час.
#Да се изчисли и принтира брутното заплащане

# print("How many hours will you work")
# hours = int(input())

# print("What's the hourly rate?")
# hrate = float(input())

# taxpercent = 0.1218 #12.18%
# gross = hours * hrate
# net = gross * (1 - taxpercent)
# print(f"The gross salary is {round(gross,2)} leva")
# print(f"The net salary is {round(net,2)} leva")

#Прочетете число, което ще бъде някакви минути. Искаме да го преобразуваме в часове и минути    
# print("How many minutes?")
# num = int(input())

# days = num // 1440 #number of mins in a day
# hours = num // 60
# minutes = num % 60
# print(f"This is {days} day(s), {hours} hour(s), and {minutes} minute(s)")

print('Input number')
num = int(input())

if num % 2 == 0:
    print("This number is even!")
else:
    print("This number is not even.")