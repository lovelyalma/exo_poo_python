class Rectangle():
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width
    
    def Perimeter(self):
        perimeter =  (self.lenght + self.width) * 2
        return perimeter
    
    def Area(self):
        area = self.lenght * self.width
        return  area
    
    def Display(self):
        return(f"Ce rectangle a {self.lenght}m  de longueur, {self.width} de largeur, {self.Perimeter()}m de perimetre et {self.Area()}m2 de surface")
    
Rectangle_01 = Rectangle(600, 250)

print(Rectangle_01.Display())
