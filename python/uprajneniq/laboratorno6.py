# Създайте обектно ореиентирана система, която управлява автомобили за даване под наем
# Използвайте класове, наследяване, инкапсулация и добра конструираност на кода

# Абстракция(скриване на данни от потребителя), Полиморфизъм(един обект може да има много форми), Наследяване, Капсулация

# id, brand, model, year, bazova cena na den, probeg, tip gorivo, neobhodima kategoria shof knijka, 
# status dali e nalichen ili ne
# Класа трябва да има методи за: Изчисляване за цена на наемането (трябва да се overwrite-ва); 
# маркиране като наличен или неналичен;
# метод за представяне на информация за автомобила (__str__)

# Подкласове на кар - economy car (10% отстъпка от базовата цена), premium car(50% увеличение на базовата цена), 
# SUV (30% увеличение), electric car (20% отстъпка от базовата цена)

# -------------------------------- #

# Клас Customer със следните св-ва - име, телефон, мейл, категория книжка, списък с резервации
# Методи - проверка дали клиентът може на наеме дадена кола; добавяне на резервации

# Клас Reservation - автомобил, клиент, брой дни, крайна цена, статус (pending,active,completed,canceled)
# Методи - активиране на резервацията, приключване на резервацията, отказване на резервация

# Клас CarRental - да управлява списъка с автомобили (да доб и прем, да показва наличните и да търсим по марка или модел), 
# списъка с клиенти (да доб или махаме клиенти и да ги търсим по имейл и телефон), 
# списък с резервации (да създава резервазия с проверка за валидност, да актуализираме, приключваме и отказваме тези резерваци )


class Car:
    def __init__(self,id,brand,model,year,baseDailyPrice,probeg,fuel,licenceCar,status):
        self.id = id
        self.brand = brand
        self.model = model
        self.year = year
        self.baseDailyPrice = baseDailyPrice
        self.probeg = probeg
        self.fuel = fuel
        self.licenceCar = licenceCar
        self.status = status

    def rentPrice(self,daysRent,totalPrice): 
        self.daysRent = daysRent
        self.totalPrice = totalPrice
        totalPrice = (f"Трябва да платите {self.baseDailyPrice * self.daysRent}")

    def carStatus(self):
        if self.status is True:
            print("Колата е налична.")
        elif self.status is False:
            print("Колата не е налична.")

    def info(self):
        print(self.brand,self.model,self.year,self.baseDailyPrice,self.probeg,self.licenceCar,self.status)

class Economy(Car):
    def __init__(self,baseDailyPrice,carType):
        Car.__init__(baseDailyPrice)
        self.carType = carType
        self.baseDailyPrice *= 0.9

class Premium(Car):
    def __init__(self,baseDailyPrice,carType):
        Car.__init__(baseDailyPrice)
        self.carType = carType
        self.baseDailyPrice *= 1.5

class SUV(Car):
    def __init__(self,baseDailyPrice,carType):
        Car.__init__(baseDailyPrice)
        self.carType = carType
        self.baseDailyPrice *= 1.3

class Electric(Car):
    def __init__(self,id,baseDailyPrice,carType):
        Car.__init__(id,baseDailyPrice)
        self.carType = carType
        self.baseDailyPrice *= 0.8

class Customer():
    def __init__(self,name,tel,email,licenceOwned,reservList,id,brand,model,year,licenceCar):
        self.name = name
        self.tel = tel
        self.email = email
        self.licenceOwned = licenceOwned
        self.reservList = reservList
        Car.__init__(id,brand,model,year,licenceCar)
        self.reservList = list(self.reservList)

    # Може ли клиентът да наеме кола?
    def canIRent(self):
        if self.licenceOwned == Car.licenceCar:
            print("Можете да наемете колата.")
        else: 
            print("Не можете да наемете колата.")

    # Добавяне на резервация
    def addReservation(self):
        self.reservList.append([self.name, self.tel, self.tel, Car.id, Car.brand, Car.model, Car.year, Reservation.resStatus])

class Reservation():
    def __init__(self,name,tel,email,id,daysRent,totalPrice,resStatus):
        self.resStatus = resStatus
        Car.__init__(id,daysRent,totalPrice)
        Customer.__init__(name,tel,email)

    # Активиране на резервация
    def actRes(self):
        self.resStatus = "Active Reservation."

    # Изпълняване на резервация
    def complRes(self):
        self.resStatus = "Complete Reservation."

    # Отказване на резервация
    def cancelRes(self):
        self.resStatus = "Cancelled Reservation."

class CarRental():
    def __init__(self,carList,customerList,resList,id,brand,model,year,name,tel,email,resStatus):
        self.carList = list(carList)
        self.customerList = list(customerList)
        self.resList = list(resList)
        Car.__init__(id,brand,model,year)
        Customer.__init__(name,tel,email)
        Reservation.__init__(resStatus)

    def addCar(self):
        self.carList.append([Car.id,Car.brand,Car.model,Car.year])
    def removeCar(self):
        self.carList.remove([Car.id,Car.brand,Car.model,Car.year])
    def carSearchBrand(self):
        Car.brand = str(input())
        for i in self.carList:
            if Car.brand in i:
                print(i)
    def carSearchModel(self):
        Car.brand = str(input())         
        for i in self.carList:
            if Car.model in i:
                print(i)

    def addCustomer(self):
        self.customerList.append([Customer.name,Customer.tel,Customer.email])
    def removeCustomer(self):
        self.customerList.remove([Customer.name,Customer.tel,Customer.email])
    def customerSearchTelEmail(self):
        Customer.tel = str(input())
        Customer.email = str(input())
        for i in self.customerList():
            if Customer.tel in i or Customer.email in i:
                print(i)

    def printValidRes(self):
        for i in self.resList:
            if Reservation.resStatus == "Active":
                print(i)
    def activateRes(self):
        Reservation.resStatus == "Active"
    def completeRes(self):
        Reservation.resStatus == "Completed"
    def cancelRes(self):
        Reservation.resStatus == "Cancelled"
