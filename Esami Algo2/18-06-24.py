"""
Progettazione di Algoritmi – Esame 18 giugno 2024

Esercizio 1. Dare lo pseudocodice di un algoritmo O(n^2) che prende in input un array A[] di interi distinti
di lunghezza n e trova la lunghezza massima di una sottosequenza crescente nell'array.
Per esempio, se A = [1, 4, 2, 6, 3, 8, 5], l'algoritmo restituisce "4" per la sottosequenza crescente "1, 2, 3, 5".

Esercizio 2. Dare lo pseudocodice di un algoritmo che prenda in input il vettore dei padri di un albero P[]
e trova l'elenco di vertici che non sono foglie nell'albero. L'algoritmo dovrebbe avere complessità O(n).

Esercizio 3. Dare lo pseudocodice di un algoritmo che prende in input un grafo non-diretto e connesso
con ogni vertice colorato o rosso o blu e restituisce in output un albero di copertura con un numero massimo
di archi con entrambi i vertici dello stesso colore (quindi il numero massimo di archi colorati rosso-rosso
oppure blu-blu).

Esercizio 4. Dare lo pseudocodice di un algoritmo O(n) che prende in input un array A[] di lunghezza n di
numeri reali e trova la differenza massima tra due elementi di A.
Per esempio, se l'input è A = [1, 4, -5, 2, 3.5, 9], l'output dovrebbe essere 14 = 9 - (-5).
"""

import networkx as nx


def func1(a):
    n = len(a)
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if a[i] > a[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


def func2(p):
    parents = [False] * len(p)
    for parent in p:
        parents[parent] = True

    return [i for i in range(len(p)) if parents[i] == True]


from unionFind import UnionFind


def func3(g: nx.Graph):
    edges = sorted(
        g.edges, key=lambda e: g.nodes[e[0]]["color"] != g.nodes[e[1]]["color"]
    )

    uf = UnionFind(len(g))
    tree = []
    for u, v in edges:
        if uf.find(u) != uf.find(v):
            uf.unify(u, v)
            tree.append((u, v))
    return tree


def func4(a):
    return max(a) - min(a)
