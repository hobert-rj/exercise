class Account:
    def __init__(self, credit):
        if credit >= 0:
            self.credit = credit
        else:
            print("Err. Credit can not be less than zero!")
            self.credit = 0

    def addCredit(self, value):
        self.credit += value

    def debit(self, value):
        self.credit -= value

    def getBalance(self):
        return f"Your balance is: {self.credit}"


acc = Account(5000)
acc.addCredit(500)
print(acc.getBalance())
acc.debit(50)
print(acc.getBalance())
