class Wallet:
    def __init__(self):
        self.balance = 0

    def add_money(self, amount):
        self.balance += amount

    def spend_money(self, amount):
        if amount > self.balance:
            print("Недостаточно средств")
        else:
            self.balance -= amount
wallet = Wallet()

wallet.add_money(100)
print(wallet.balance)   

wallet.spend_money(30)
print(wallet.balance)   

wallet.spend_money(100) 
print(wallet.balance)   
