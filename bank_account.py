class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print("deposited:", amount)
        print("new balance:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("insufficient!")
        else:
            self.__balance -= amount
            print("withdrawn:", amount)
            print("remaining balance:", self.__balance)

    def get_balance(self):
        print("current balance:", self.__balance)



a1 = BankAccount()
a2 = BankAccount()


print("account 1")
a1.deposit(5000)
a1.withdraw(3000)
a1.get_balance()

print("account 2")
a2.deposit(2000)
a2.withdraw(15000)
a2.get_balance()