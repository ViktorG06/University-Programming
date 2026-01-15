import random

#zad 1
# def FindDayWinner(*results):
#     team1_wins = results.count("Team1")
#     team2_wins = results.count("Team2")
#     if team1_wins > team2_wins:
#         return "Team1"
#     elif team2_wins > team1_wins:
#         return "Team2"
#     else:
#         return "Tie"

# print(FindDayWinner("Team1", "Team2", "Team2", "Team2", "Team1")) 

#zad2
# def CheckPerfectNumber(n):
#     if n < 2:
#         return False
#     divisors_sum = sum(i for i in range(1,n) if n % i == 0)
#     return divisors_sum == n 

# numbers = [6,18,496,28,120]
# perfect_numbers = [num for num in numbers if CheckPerfectNumber(num)]
# print(perfect_numbers)

# #zad 3

def BinaryToDecimal(binary_str):
    decimal = 0
    for i, digit in enumerate(reversed(binary_str)):
        decimal += int(digit) * (2 ** i)
    return decimal

print(BinaryToDecimal("1101"))

#zad 4
def DecimalToBinary(decimal_str):
    binary = []
    decimal_str = int(decimal_str)
    while decimal_str > 0:      
        binary.append(decimal_str % 2)
        decimal_str = decimal_str // 2
    if decimal_str == 0:
        binary.append(0)
    binary = int(''.join(map(str, binary)))
    return binary

print(DecimalToBinary("23"))

#zad 5
l1 = []
l2 = []
totalSumList = []

def ListSums(l1,l2):
    if len(l1) < len(l2):
        for i in range (0,len(l2)-len(l1)):
            l1.append(l1[i])
    if len(l2) < len(l1):
        for i in range (0,len(l1)-len(l2)):
            l2.append(l2[i])

    for i in range(0,len(l1)):
        totalSumList.append(l1[i] + l2[i])

    return totalSumList

print(ListSums([1,4,6,2],[5,4,8,3,1]))

#zad 6
n = 10
avMinMaxList = []

def AvMinMax(randList):
    avMinMaxList.append(sum(randList)/len(randList))
    avMinMaxList.append(min(randList))
    avMinMaxList.append(max(randList))

    print(randList)
    return avMinMaxList
print(AvMinMax(randList = [random.randint(1, 100) for i in range(n)]))

# zad7

def randWord(word,numbers):
    pass
print(randWord("Perfection", numbers=[random.int(1,len(word))]))