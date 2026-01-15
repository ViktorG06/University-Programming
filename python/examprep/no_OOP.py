# #zad 1
# numList = []
# evenSum = 0
# oddCount = 0

# while True:
#     n = int(input("How many numbers? "))
#     if n >= 1 and n <= 100:
#         print(f"Input {n} number(s)")   
    
#         for i in range(0,n):
#             m = int(input())
#             numList.append(m) 

#         print(f"Max: {max(numList)}")

#         for i in numList:
#             if i % 2 == 0:
#                 evenSum += i
#             else:
#                 oddCount += 1
#         print(f"Sum of even numbers: {evenSum}")
#         print(f"Count of odd numbers: {oddCount}")

#         break
    
#     else:
#         print("Please input a number between 1 and 100!")



# # zad 2
# def count_vowels(text):
#     vowels = 0
#     text = text.lower()
#     text = list(text)
#     for i in text:
#         if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
#             vowels +=1
#     return vowels

# count_vowels("Bulgaria")
# print(f"Vowels count: {vowels}")

# zad 3


def filter_positive(numbers):
    positive = []
    for n in numbers:
        if n > 0:
            positive.append(n)
    return positive

nums = [1,3,-2,4,0,-7,-5]
result = filter_positive(nums)
print(f"Positive numbers: {result}")

