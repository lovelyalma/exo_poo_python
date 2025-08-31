class Geometry():
    def __init__(self):
        pass
    
    def trianglePerimeter(self, a, b ,c):
        perimeter = a + b + c
        return perimeter
    
triangle_01 = Geometry()
print(triangle_01.trianglePerimeter(23, 45, 82))