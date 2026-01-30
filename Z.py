class Circle:
    def __init__(self,r):
        self.radius = r

    def area(self):
        return 3.14 * ( self.radius**2)

    def primeter(self):
        return 2*3.14*self.radius
    
c1 = Circle(4)
print(c1.primeter())