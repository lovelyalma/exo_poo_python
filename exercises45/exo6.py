import math

class Calculation():
    
    def __init__(self):
        pass
    
    @staticmethod
    def listDiv(number):
        Ldiv = []
        for i in range(int(math.sqrt(number)) + 3):
            if i == 0:
                continue
            if number % i == 0:
                Ldiv.append(i)
        print(f"\n-- La liste des / du diviseur(s) de '{number}' -- \n")
        return(Ldiv)
    
    def listDivPrim(number):
        Ldiv = []
        for i in range(int(math.sqrt(number)) + 3):
            if i == 0:
                continue
            if number % i == 0:
                if i >= 10:
                    break
                Ldiv.append(i)
        print(f"\n-- La liste des / du diviseur(s) de '{number}' -- \n")
        return(Ldiv)
    
print(Calculation.listDivPrim(288))