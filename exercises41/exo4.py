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
    
class Parallepipede(Rectangle):
    height = 300
    
    def __init__(self, lenght, width, height):
        self.rectangle = Rectangle(lenght, width)
        self.height = height
    
    def Volume(self):
        volume = self.rectangle.Area() * self.height
        return(f"le volume du parallepipede est {volume}")
    
ParallepipedeRectangle = Parallepipede(600, 300, 740)

print(ParallepipedeRectangle.Volume())
