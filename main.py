#21-m
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, new_balance):
        if new_balance >= self.__balance:
            self.__balance = new_balance
        else:
            print("Balans kamaytirilmaydi")
            
b1 = BankAccount("ali", 5000)

print(b1.owner)
print(b1.get_balance())

b1.set_balance(5000)
print(b1.get_balance())

b1.set_balance(6666)
print(b1.get_balance())
