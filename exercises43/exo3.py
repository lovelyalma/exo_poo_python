class BankAccount:
    
    accountNumber:int = 23755
    name:str = "bcg-bank"
    balance = 0
    
    def __init__(self, accountNumber, name, balance):
        self.accountNumber = accountNumber
        self.name = name
        self.balance = balance
       
    def Deposit(self, montant):
        self.balance = self.balance + montant
        return self.balance
        
banque_01 = BankAccount(1, "cfa bank", 2000)
banque_01.Deposit(2000)

print(banque_01.__dict__)
