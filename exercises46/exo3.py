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
    
print(f"\n{Book.View()}\n")