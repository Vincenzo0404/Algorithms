"""
Dato in input un Albero T rappresentato tramite vettore dei padri
Trovare il lowest common ancestor di una lista di k nodi dati in input
e determinare le distanze di ciascun nodo dall'LCA in tempo O(n)
"""

import numpy as np


def kLCA(t: list[int], nodes: list[int]) -> list[int]:
    n = len(t)
    K = len(nodes)

    def find_LCA():
        count = np.zeros(n, dtype=int)
        for node in nodes:
            u = node
            while u != -1:
                count[u] += 1
                if count[u] == K:
                    return u  # return immediato appena trovi l'LCA
                u = t[u]
        return -1  # fallback, teoricamente non serve

    # Trova l'LCA tramite la inner function
    lca = find_LCA()

    # Calcola le distanze dall'LCA
    dist = np.zeros(K, dtype=int)
    for i, node in enumerate(nodes):
        u = node
        d = 0
        while u != lca:
            u = t[u]
            d += 1
        dist[i] = d

    return dist.tolist()


# Albero:
#      0
#     / \
#    1   2
#   / \
#  3   4

t = [-1, 0, 0, 1, 1]  # vettore dei padri
nodes = [3, 4]

dist = kLCA(t, nodes)
print(dist)  # Expected: [1, 1], LCA = 1


# Albero lineare: 0-1-2-3-4
t = [-1, 0, 1, 2, 3]
nodes = [2, 4]

dist = kLCA(t, nodes)
print(dist)  # Expected: [0, 2], LCA = 2


# Albero:
#      0
#     / \
#    1   2
#   /     \
#  3       4

t = [-1, 0, 0, 1, 2]
nodes = [3, 4]

dist = kLCA(t, nodes)
print(dist)  # Expected: [2, 2], LCA = 0


# Albero:
#       0
#      / \
#     1   2
#    /|   |\
#   3 4   5 6

t = [-1, 0, 0, 1, 1, 2, 2]
nodes = [3, 4, 5]

dist = kLCA(t, nodes)
print(dist)  # Expected: [2, 2, 2], LCA = 0
