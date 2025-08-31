class Circle ():
    
    def __init__(self, a, b, r):
        self.a = a
        self.b = b
        self.r = r
    
    @classmethod
    def Area(cls, circle):
        area = (circle.r ** 2) * 3.14
        return(f"La surface est {area} m2")
    
circle_01 = Circle (34, 67, 20)
    
print(Circle.Area(circle_01))