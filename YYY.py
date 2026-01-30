"""Create Account class with 2 attributes - balance & account no. 
Create methods for debit, credit & printing the balance."""
class Account:
    def __init__(self,acc,bal):
        self.acc = acc
        self.balance = bal

    def debit(self,amount):
        self.balance -= amount
        print("amount debited is ",amount,"current balance is",self.balance)

    def credit(self,amount):
        self.balance += amount
        print("amout creadited is",amount,"currnet balance",self.crntbal())

    def crntbal(self):
        return self.balance

cust1 = Account(342342,789)
cust1.credit(500)
cust1.debit(600)
