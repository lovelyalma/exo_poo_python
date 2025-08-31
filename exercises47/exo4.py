class Geometry():
    def __init__(self):
        pass
    
    def triangleIsoscel(self, a, b ,c):
        if a == b or a == b or a == c or b == c:
            return True
        return False
    
triangle_01 = Geometry()
print(triangle_01.triangleIsoscel(23, 45, 4))