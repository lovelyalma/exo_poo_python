class Calculation():
    
    def __init__(self):
        pass
    
    def tableMult(self, number):
        for i in range(11):
            x = number * i
            print(f"\n{number} * {i} = {x}")
        return True
    
    def allTablesMult(self):
        for i in range(11):
                print(f"\n-- La table de multiplication de {i} --\n")
                for elt in range(11):
                    x = i * elt
                    print(f" {i} * {elt} = {x}")
        return True

number = Calculation()

print(number.allTablesMult())