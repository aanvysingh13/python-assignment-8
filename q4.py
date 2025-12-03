def line_intersection(a1, b1, c1, a2, b2, c2):
    
    D = a1*b2 - a2*b1

    if D == 0:
        return None  

    x = (c1*b2 - c2*b1) / D
    y = (a1*c2 - a2*c1) / D

    return (x, y)

a1, b1, c1 = 2, -1, 4
a2, b2, c2 = 1,  1, 5

result = line_intersection(a1, b1, c1, a2, b2, c2)

if result is None:
    print("Lines are parallel or coincident.")
else:
    print("Intersection point:", result)

