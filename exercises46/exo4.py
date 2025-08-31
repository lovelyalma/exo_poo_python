class Book():
    Title = "Au bonheur des dames"
    Author = "Jean Pail Renard"
    Price = 23000
    
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    
    @staticmethod    
    def View():
        return(f"Il s'agit du livre {Book.Title} fais par {Book.Author}, Il coute {Book.Price}FCFA")
    
    def Display(self):
        return(f"\nje m'appele {self.name} et j'ai {self.balance} dans on compte. Il s'agit du livre {Book.Title} fais par {Book.Author}, Il coute {Book.Price}FCFA\n" )
    
    
personne_01 = Book("kana", 23000)
 
print(personne_01.Display())     