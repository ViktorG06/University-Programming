class BankAccount():
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        balance += amount
    
    def withdraw(self,amount):
        if amount < balance:
            print("Insufficient Funds")
        else:
            balance -= amount
    def get_balance(self):
        return self.balance


def transfer(from_acc, to_acc, amount):
    from_acc = BankAccount("Ivan",500)
    to_acc = BankAccount("Hristo",750)

        
