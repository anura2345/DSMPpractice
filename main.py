class Point:
    def __init__(self,x,y):
        self.x_cod = x
        self.y_cod = y
    def __str__(self):
        return "({},{})".format(self.x_xod,self.y_cod)
    def eucledian_distance(self,other):
        return ((other.y_cod-self.y_cod)**2 + (other.x_cod - self.x_cod)**2)**0.5
    def distance_from_origin(self):
        return self.eucledian_distance(Point(0,0))
p = Point(10,10)
print(p.distance_from_origin())