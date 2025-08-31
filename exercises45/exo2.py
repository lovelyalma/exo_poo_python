class Coputation():
    
    def __init__(self):
        pass
    
    def Factorial(self, number):
        
        my_list = []
        for i in range(number + 1):
            if i == 0 or i == number:
              continue
            my_list.append(i)
        my_list = my_list[::-1]
        
        factorial = number
        
        for elt in my_list:
            factorial = factorial * elt
            
        return(f"\nteh factorial of {number} is {factorial}\n")
        
number = Coputation()
print(number.Factorial(4))