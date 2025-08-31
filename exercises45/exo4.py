import math

class Calculation:
    
    def __init__(self):
        pass
    
    def testPrim(self, number:int):
        if number <= 1 :
            return False
        if number == 2 :
            return True
        if number % 2 == 0:
            return False
        for i in range(3, int(math.sqrt(number)) + 1, 2):
            if number % i == 0 :
                return False
            return True
                
number = Calculation()
print(number.testPrim(3))