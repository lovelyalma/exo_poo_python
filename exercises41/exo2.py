class Rectangle():
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width
    
    def Perimeter(self):
        perimeter =  (self.lenght + self.width) * 2
        return(f"\n Le perimetre du rectangle est {perimeter} m \n") 
    
    def Area(self):
        area = self.lenght * self.width
        return(f"L'aire du rectangle est de {area} m2 \n")
    
Rectangle_01 = Rectangle(600, 250)

print(Rectangle_01.Perimeter())
print(Rectangle_01.Area())
