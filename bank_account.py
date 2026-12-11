class BankAccount:
    def init(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریز باید مثبت باشد")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount


account = BankAccount("Ali", 5000)
print(account.balance)

account.deposit(2000)
print(account.balance)

account.withdraw(1000)
print(account.balance)

try:
    account.balance = -500
except ValueError as error:
    print(error)
