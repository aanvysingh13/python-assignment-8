import math

def distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

def closest_point_on_segment(S, E, P):
   
    SE = (E[0] - S[0], E[1] - S[1])
    
    SP = (P[0] - S[0], P[1] - S[1])

    se_len_sq = SE[0]**2 + SE[1]**2
    dot = SP[0]*SE[0] + SP[1]*SE[1]

    if se_len_sq == 0:
        return S  

    t = dot / se_len_sq

    t = max(0, min(1, t))

    Cx = S[0] + t * SE[0]
    Cy = S[1] + t * SE[1]

    return (Cx, Cy)

S = (2, 3)
E = (10, 7)
P = (6, 1)

segment_length = distance(S, E)
print("1. Length of segment SE:", segment_length)

closest_point = closest_point_on_segment(S, E, P)
print("2. Closest point on segment SE to P:", closest_point)

dist_to_segment = distance(P, closest_point)
print("3. Distance from P to segment SE:", dist_to_segment)
