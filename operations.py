import math
from typing import Tuple, Iterable

Vector = Tuple[float, float]

def add_vectors(*vecs: Vector) -> Vector:
    x = sum(v[0] for v in vecs)
    y = sum(v[1] for v in vecs)
    return (x, y)

def magnitude(v: Vector) -> float:
    return math.hypot(v[0], v[1])

def dot(a: Vector, b: Vector) -> float:
    return a[0]*b[0] + a[1]*b[1]

def _is_zero(v: Vector) -> bool:
    return math.isclose(v[0], 0.0, abs_tol=1e-12) and math.isclose(v[1], 0.0, abs_tol=1e-12)

def angle_between(a: Vector, b: Vector) -> float:
    if _is_zero(a) or _is_zero(b):
        return 0.0
    dot_ab = dot(a, b)
    mag_a = magnitude(a)
    mag_b = magnitude(b)
    cos_theta = dot_ab / (mag_a * mag_b)
    cos_theta = max(-1.0, min(1.0, cos_theta))
    return math.degrees(math.acos(cos_theta))

def projection(a: Vector, b: Vector) -> Vector:
    if _is_zero(b):
        return (0.0, 0.0)
    mag_b_sq = b[0]*b[0] + b[1]*b[1]
    scalar = dot(a, b) / mag_b_sq
    return (scalar * b[0], scalar * b[1])