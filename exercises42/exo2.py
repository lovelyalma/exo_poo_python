class Person:
    def __init__(self, name:str, age:str):
        self.name = name
        self.age = age
    
    def Display(self):
        return(f"my name is {self.name} et i have {self.age} years old")
    
    def affichage(self):
        return(f"je m'appelle {self.name}")
    
    
persone_01 = Person("kana", 18)  

print(persone_01.Display())