# Zad 1
import random

num_list = []
try:
    n = int(input())
    if n > 20 and n < 40:
        for i in range(n):
            num_list.append(random.randint(2,200))
    else:
        print("Въведете число от 20 до 40!")
except ValueError:
    print("Въвете цяло число можду 20 и 40.")

num_list.remove(min(num_list))

even_sum = 0
for index in range(len(num_list)):
    if index % 2 == 0:
        even_sum += num_list[index]

zero_count = 0
for i in num_list:
    if i % 10 == 0:
        zero_count += 1

sec_list = []
for n in num_list:
    if (n % 3 == 0) != (n % 4 == 0):
        sec_list.append(n)

sec_average = sum(sec_list) / len(sec_list)

max_index = sec_list.index(max(sec_list))

# Zad 2
class BankAccount:
    def __init__(self,account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self,d):
        self.balance += d

    def withdrawing_money(self, w):
        if self.balance >= w:
            self.balance -= w 
        else:
            print("Insufficient funds.")

    def print_info(self):
        print(f"Account number: {self.account_number}, Name: {self.name}, Balance: {self.balance}")

ivan = BankAccount(1, "ivan", 680)
george = BankAccount(2, "george", 1500)
anna = BankAccount(3, "anna", 320)
ahmed = BankAccount(4, "ahmed", 340)
julia = BankAccount(5, "julia", 90)
boyan = BankAccount(6, "boyan", 676)
nadia = BankAccount(7, "nadia", 1830)
peter = BankAccount(8, "peter", 1300)
max = BankAccount(9, "max", 2003)
glenn = BankAccount(10, "glenn", 881)

account_list = [ivan, george, anna, ahmed, julia, boyan, nadia, peter, max, glenn]

def max_balance():
    return max(account_list, key=lambda account: account.balance)

def sort_by_name():
    account_list.sort(key=lambda account: account.name, reverse = True)