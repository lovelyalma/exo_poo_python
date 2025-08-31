class Coputation():
    
    def __init__(self):
        pass
    
    def Sum(self, number):
        sum = 0
        for i in range(number + 1):
            if i == 0 :
                continue
            sum = sum + i
        return(f"\nla somme des {number} premiers entiers est de {sum}\n")
        
number = Coputation()
print(number.Sum(4))