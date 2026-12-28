class account:
    def __init__(self, initial_balance=0):
        self.balance = max(0, initial_balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
        else:
            print("invalid deposit amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("invalid withdraw amount")

    def display_balance(self):
        print(f" balance: {self.balance}")

acc = account(1000)
acc.deposit(700)
acc.withdraw(200)
acc.display_balance()