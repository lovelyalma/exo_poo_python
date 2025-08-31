class BankAccount:
    
    accountNumber:int = 23755
    name:str = "bcgbank"
    balance = 230000000
    
    def __init__(self, accountNumber, name, balance):
        self.accountNumber = accountNumber
        self.name = name
        self.balance = balance
        
   
        