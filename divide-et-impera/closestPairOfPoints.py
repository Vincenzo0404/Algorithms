"""
funzione di costo:
    -T(n) = 2T(n/2) + n log n
    -T(1) = O(1)



"""

import math


def closest_pair(points: list[tuple[int, int]]):
    n = len(points)
    if n == 2:
        return math.dist(points[0], points[1])
    if n == 3:
        return min(
            math.dist(points[0], points[1]),
            math.dist(points[1], points[2]),
            math.dist(points[2], points[0]),
        )

    m = n // 2
    d_min = min(closest_pair(points[0:m]), closest_pair(points[m:n]))
    stripe = [point for point in points if abs(point[0] - points[m][0]) <= d_min]
    stripe.sort(key=lambda x: x[1])
    for i in range(len(stripe)):
        for j in range(1, 9):
            k = i + j
            if k > len(stripe) - 1:
                break
            dist = math.dist(stripe[i], stripe[k])
            if dist < d_min:
                d_min = dist
    return d_min


def minimum_distance(points: list[tuple[int, int]]):
    return closest_pair(sorted(points, key=lambda x: x[0]))


points = [(0, 0), (3, 4), (7, 6), (1, 1), (2, 2)]
print(minimum_distance(points))  # dovrebbe dare qualcosa come 1.41

points = [(0, 0), (3, 4), (10, 10)]
# Distanza tra (0,0) e (3,4) è 5
print(minimum_distance(points))  # Atteso: 5.0


points = [(10, 0), (20, 0), (30, 0)]
# Tre punti su una retta orizzontale, distanti 10 l’uno dall’altro
print(minimum_distance(points))  # Atteso: 10.0


points = [(2, 2), (2, 2), (8, 8)]
# Due punti identici
print(minimum_distance(points))  # Atteso: 0.0

points = [(0, 0), (0, 5), (5, 5), (5, 0)]
# Ogni lato del quadrato è di lunghezza 5
print(minimum_distance(points))  # Atteso: 5.0

points = [(0, 0), (2, 0), (5, 0), (5, 3)]
# Le distanze più piccole: tra (0,0)-(2,0) = 2 e (5,0)-(5,3) = 3
print(minimum_distance(points))  # Atteso: 2.0
