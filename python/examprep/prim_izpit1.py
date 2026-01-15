#zad 1
import random

mylist_15 = [random.randint(-100,-1) for i in range(15)]


print(max(mylist_15))

sum_mylist_15 = sum(mylist_15)

mylist_dev3 = [num for num in mylist_15 if num % 3 == 0]
mylist_15.sort()

for i in mylist_dev3:
    if i % 2 == 1:
        mylist_dev3.remove(i)

#zad 2

class Market:
    def __init__(self,barcode,name,manufacturer,price,quantity):
        self.barcode = barcode
        self.name = name
        self.manufacturer = manufacturer
        self.price = price
        self.quantity = quantity
    
    def product_info(self):
        print(self.barcode, self.name, self.manufacturer, self.price, self.quantity)

    def change_barcode(self):
        self.barcode = self.barcode

    def change_quantity(self):
        self.quantity = self.quantity

bread = Market(1023,"bread","dobruja",1.2,10)
milk = Market(2310,"milk","balkan",2,6)
feta = Market(1102,"feta","balkan",5,12)

product_list = [bread, milk, feta]

def search_by_barcode(product_list,barcode):    
    for p in product_list:
        if p.barcode == barcode:
            p.product_info()

def search_by_man(product_list,manufacturer):
    for m in product_list:
        if m.manufacturer == manufacturer:
            m.product_info()

def sell_product_by_name(product_list, name, num):
    wrong = 0
    name=input("Input name:")
    for p in product_list:
        if name == p.name:
            num=int(input("Input quantity: "))

            if p.quantity >= num:
                print("Успешна продажба!")
                p.quantity -= num
            else:
                print("Недостатъчна наличност")
            break
        else:
            wrong +=1
            continue
    if wrong == len(product_list):
        print("Не е открит такъв продукт")
# search_by_barcode(product_list,barcode=int(input("Input barcode: ")))
# search_by_man(product_list,manufacturer=input("Input manufacturer: "))
sell_product_by_name(product_list, name=any, num=0)
