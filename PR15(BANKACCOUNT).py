class BankAccount:

    def __init__(
        self,
        owner,
        account_number,
        balance=0
    ):
        self.owner = owner
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):

        if amount > self.balance:
            raise ValueError(
                "Недостатньо коштів на рахунку."
            )

        self.balance -= amount

    def check_balance(self):
        return self.balance


account = BankAccount(
    "Іван",
    "123456789",
    1000
)

account.deposit(500)

try:
    account.withdraw(300)

    print(
        "Баланс:",
        account.check_balance()
    )

except ValueError as error:
    print(error)