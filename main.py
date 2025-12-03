from vector_pkg import operations as ops

Ax, Ay = map(float, input("Enter A (x y): ").split())
Bx, By = map(float, input("Enter B (x y): ").split())
Cx, Cy = map(float, input("Enter C (x y): ").split())

A = (Ax, Ay)
B = (Bx, By)
C = (Cx, Cy)

R = ops.add_vectors(A, B, C)
print("\n1. Resultant Vector R =", R)

print("\n2. Magnitudes:")
print("|A| =", ops.magnitude(A))
print("|B| =", ops.magnitude(B))
print("|C| =", ops.magnitude(C))

print("\n3. Dot Products:")
print("A · B =", ops.dot(A, B))
print("A · C =", ops.dot(A, C))
print("B · C =", ops.dot(B, C))

print("\n4. Angles Between Vectors (degrees):")
print("Angle(A, B) =", ops.angle_between(A, B))
print("Angle(A, C) =", ops.angle_between(A, C))
print("Angle(B, C) =", ops.angle_between(B, C))

proj = ops.projection(A, B)
print("\n5. Projection of A onto B =", proj)