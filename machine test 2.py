class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        if amount <=0:   
            raise ValueError("deposit amount must be positive.")

        self.balance +=amount
        return self.balance
    def withdraw(self,amount):
        if amount <= 0:    
            raise ValueError("withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("insufficent balance.")
        self.balance -= amount
        return self.balance

    def get_balance(self):
        return self.balance
        
o=Bank("rahul",12000)
o.deposit(1000)
o.withdraw(10000)
print(o.get_balance())
