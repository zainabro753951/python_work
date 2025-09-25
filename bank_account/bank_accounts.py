class BankAccount:
    """Bank managment systen"""

    def __init__(self, initial_amount, acc_name):
        self.balance = initial_amount
        self.name = acc_name
        print(
            f"\nYour account {self.name} has been created.\nBalance is {self.balance:.2f}"
        )

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Insufficient balance!")

    def check_amount(self):
        print(f"{self.name} You have {self.balance}$")
