
# n = 30
# if n == 15:
#     print("n = 15")
# elif n < 35:
#     print("n = 35")
# else:
#     print("hi")

#Въвеждаме от клавиатурата години. Искаме първо да проверим дали сме пълнолетни (ако да, да получим съобщение, че сме)
#Също така да проверим дали сме непълнолетни и дали сме в пенсионна възраст (и пак да се изпише съобщение)
# print("На колко сте години?")
# age = int(input())

# if age in range(0,18):
#     print("Вие сте непълнолетни")
# elif age in range(18,65):
#     print("Вие сте пълнолетни.")
# elif age >= 65:
#     print("Вие сте в пенсионна възраст.")


#Искаме да сумираме числата от 1 до 100 и да принтираме резултата
# sum = 0
# for i in range(1,101):
#     sum += i
# print(sum)

#Искаме да принтираме всяка главна буква от думата PyThoN
# word = "PyThoN"
# for i in word:
#     if i.isupper():
#         print(i)

# word = list(word)
# word.reverse()
# for letter in word:
#     print(letter)

#Искаме да отпечатаме броят на буквите на дума, която въвеждаме с клавиaтурата
# word = str(input())
# word = list(word)
# num_letters = 0

# for letter in word:
#     num_letters += 1
# print(num_letters)

#Да се напише програма, която въвежда число n и печата триъгълник от звездички
# num = int(input("input number: "))
# for i in range(1, num + 1):
#     print(i * "*")

#Цетриран равнобедрен триъгълник
num = int(input("Input number: "))
spaces = 0


for i in range(1, num + 1):
    spaces = (num - i) * " "
    if i == 1:
        print(spaces + "*")
    elif i == num:
        print(spaces + "*" + (i-3+i) * "*" + "*")
    else:
        print(spaces + "*" + (i-3+i) * " " + "*")

#Напишете програма, която проверява дали дадено число е просто
number = int(input("Please input a number: "))
counter = 0

for i in range (1, number+1):
    result = 0
    result = number % i

    if result == 0:
        counter += 1

if counter > 0:
    print(f"The number {number} is not prime.")
else:
    print(f"{number} is a prime number!")