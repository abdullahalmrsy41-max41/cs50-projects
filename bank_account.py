class bankaccount:
    def __init__(self, balance=0):
       self.balance = balance
       self.transaction_history = []
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transaction_history.append(("deposit", amount))
            return f"Deposited: {amount}. New balance: {self.balance}"
        
        else:
            return "Deposit amount must be positive."
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transaction_history.append(("withdraw", amount))
            return f"Withdrew: {amount}. New balance: {self.balance}"
        else:
            return "Invalid withdrawal amount."
    def get_balance(self):
        return self.balance   
