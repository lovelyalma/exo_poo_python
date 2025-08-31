class Geometry():
    a1 = 300
    a2 = 487
    b1 = 168
    b2 = 420
    
    def __init__(self):
        pass
    
    def distance(self):
        pointA = Geometry.a2 - Geometry.a1
        pointB = Geometry.b2 - Geometry.b1
        distance = pointB - pointA
        return distance
    
    def middle(self):
        distance = Geometry.distance()
        middle = distance / 2
        return(f"the middle of bipoint is {middle}")

point_01 = Geometry
print(point_01.middle)