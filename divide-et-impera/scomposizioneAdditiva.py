"""Siano X e Y due vettori di n interi, ordinati in senso crescente. Dato un intero z,
progettare un algoritmo che in O(n log n) trovi, se esiste, una coppia di indici (i, j) tali
che X[i] + Y [j] = z.

questa soluzione è O(n) non D&C, quella nlogn sif a cercando con una binary search la differenza
per sommare a z a scandendo ogni elemento di X

"""


def find_pair_2ptr(X, Y, z):
    i, j = 0, len(Y) - 1
    while i < len(X) and j >= 0:
        s = X[i] + Y[j]
        if s == z:
            return (i, j)
        elif s < z:
            i += 1
        else:
            j -= 1
    return None


# Test 1: coppia semplice
X1 = [1, 3, 5, 7, 9]
Y1 = [2, 4, 6, 8, 10]
z1 = 13
res1 = find_pair_2ptr(X1, Y1, z1)
print(
    f"Test 1: coppia trovata in indici {res1} con somma {X1[res1[0]] + Y1[res1[1]]}"
    if res1
    else "Test 1: nessuna coppia trovata"
)

# Test 2: nessuna coppia esistente
X2 = [1, 2, 3]
Y2 = [7, 8, 9]
z2 = 20
res2 = find_pair_2ptr(X2, Y2, z2)
print(
    f"Test 2: coppia trovata in indici {res2}"
    if res2
    else "Test 2: nessuna coppia trovata"
)

# Test 3: più coppie possibili, ritorna la prima trovata
X3 = [1, 2, 3, 4]
Y3 = [4, 5, 6, 7]
z3 = 7
res3 = find_pair_2ptr(X3, Y3, z3)
print(
    f"Test 3: coppia trovata in indici {res3} con somma {X3[res3[0]] + Y3[res3[1]]}"
    if res3
    else "Test 3: nessuna coppia trovata"
)

# Test 4: array con valori negativi
X4 = [-10, -5, 0, 5, 10]
Y4 = [-10, -5, 0, 5, 10]
z4 = 0
res4 = find_pair_2ptr(X4, Y4, z4)
print(
    f"Test 4: coppia trovata in indici {res4} con somma {X4[res4[0]] + Y4[res4[1]]}"
    if res4
    else "Test 4: nessuna coppia trovata"
)
