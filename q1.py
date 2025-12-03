import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

    def midpoint(self, other):
        mx = (self.x + other.x) / 2
        my = (self.y + other.y) / 2
        return Point(mx, my)

    def slope(self, other):
        if self.x == other.x:
            return None  
        return (other.y - self.y) / (other.x - self.x)

    
    def line_equation(self, other):
        m = self.slope(other)
        if m is None:
            return None, None  

        c = self.y - m * self.x
        return m, c

    def reflect_over_line(self, A, B):
    
        a = B.y - A.y
        b = A.x - B.x
        c = B.x*A.y - A.x*B.y

        d = (a*self.x + b*self.y + c) / (a*a + b*b)

        xr = self.x - 2 * a * d
        yr = self.y - 2 * b * d

        return Point(xr, yr)

A = Point(2, 3)
B = Point(8, 7)
C = Point(4, 1)

print("Distance between A and B:", A.distance(B))

mid = A.midpoint(B)
print("Midpoint of A and B: (", mid.x, ",", mid.y, ")")

m, c = A.line_equation(B)
if m is None:
    print("Line AB is vertical: x =", A.x)
else:
    print(f"Line equation: y = {m}x + {c}")

R = C.reflect_over_line(A, B)
print("Reflection of C across AB: (", R.x, ",", R.y, ")")
