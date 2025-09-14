import networkx as nx

"""
Dato in input un albero T rappresentato tramite vettore dei padri P[ ] e tre vertici
x, y, z ∈ V (T), progettare un algoritmo che in O(n) restituisca il minimo antenato
comune (Lowest Common Ancestor - LCA) dei vertici x, y e z.
Nota: con LCA(x, y, z) si intende l’antenato in comune tra i tre vertici più distante
dalla radice 

Dato che il grafo è un albero, sappiamo che per ogni coppia di nodi esiste un solo cammino tra essi
quindi sappiamo che apartire dai x, y, z se risaliamo fino a giungere tutti alla stesso livello
prima o poi questi cammini si fondono nell' LCA. Se il grafo fosse stato DAG comunque non si sarebbe potuto fare così
perché un nodo può avere più padri
"""


def lca(x, y, z, p):

    d_x = root_dist(p, x)
    d_y = root_dist(p, y)
    d_z = root_dist(p, z)

    while not (d_x == d_y == d_z):
        # Trova il nodo più lontano dalla radice
        farthest = max(d_x, d_y, d_z)
        # Porta quel nodo un livello più in alto verso la radice
        if farthest == d_x:
            x = p[x]  # x diventa suo padre
            d_x -= 1  # distanza diminuisce
        # ... stesso per y e z
        elif farthest == d_y:
            y = p[y]
            d_y -= 1
        else:
            z = p[z]
            d_z -= 1

    while not (x == y == z):
        # Tutti e tre i nodi risalgono insieme
        x = p[x]
        y = p[y]
        z = p[z]

    return x  # Il LCA comune


def root_dist(p, u):
    c = 0
    while p[u] != u:
        c += 1
        u = p[u]
    return c
