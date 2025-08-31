class Circle ():
    
    def __init__(self, a, b, r):
        self.a = a
        self.b = b
        self.r = r
    
    @classmethod
    def Area(cls, self):
        area = (self.r ** 2) * 3.14
        return(f"\nLa surface est {area} m2\n")
    
    @classmethod
    def Perimeter(cla, self):
        perimetre = (self.r) * 2 * 3.14
        return(f"le perimetre est {perimetre} m\n")
    
circle_01 = Circle (34, 67, 20)
    
print(Circle.Area(circle_01))
print(Circle.Perimeter(circle_01))