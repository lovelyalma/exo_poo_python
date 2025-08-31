class Person:
    def __init__(self, name:str, age:str):
        self.name = name
        self.age = age
    
    def Display(self):
        return(f"my name is {self.name} et i have {self.age} years old")
    
    def affichage(self):
        return(f"je m'appelle {self.name}")
    
class Student(Person):
    def __init__(self, name, age, section):
        self.student = Person(name, age)
        self.section = section
        
    def displayStudent(self):
        return( self.student.Display() + f"and i do {self.section}")
    
persone_01 = Student("kana", 18, "section ii")  

print(persone_01.displayStudent())