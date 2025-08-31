import math 

class Circle ():
    
    x = 34
    y = 82
    
    def __init__(self, a, b, r):
        self.a = a
        self.b = b
        self.r = r
    
    @classmethod
    def Area(cls, self):
        area = (self.r ** 2) * 3.14
        return(f"\nLa surface est {area} m2\n")
    
    @classmethod
    def Perimeter(cls, self):
        perimetre = (self.r) * 2 * 3.14
        return(f"le perimetre est {perimetre} m\n")
    
    @classmethod
    def testBelongs(cls, self):
        distance = ((Circle.x - self.a) ** 2) + ((Circle.y - self.b) ** 2)
        distance = math.sqrt(distance)
        if distance == self.r:
            return True
        return False
    
circle_01 = Circle (34, 67, 20)
    
print(Circle.testBelongs(circle_01))