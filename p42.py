class Bank:
    
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def display(self):
        print("Account Holder Name:", self.name)
        print("Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Error: Insufficient balance")
        else:
            self.balance -= amount
            print("Amount withdrawn:", amount)

# Creating object
b = Bank("Murthy", 10000)

b.display()
b.deposit(2000)
b.withdraw(5000)
b.withdraw(20000)   # This will show error
b.display()