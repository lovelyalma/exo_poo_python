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
    
    def Withdrawal(self, montant):
        if montant < self.balance:
            self.balance = self.balance - montant
            return self.balance
        else:
            print("le montant a retirer est inferieur a votre solde total")
            return False
    
    def bankFees(self):
        self.balance = ( self.balance * 5 ) / 100
        return self.balance
    
    def Display(self):
        return(f"le numero de compte {self.accountNumber} de la banque {self.name} a pour solde {self.balance}")
        
             
banque_01 = BankAccount(1, "cfa bank", 2000)
banque_01.Deposit(2000)
banque_01.Withdrawal(1000)
banque_01.bankFees()

print(banque_01.Display())
