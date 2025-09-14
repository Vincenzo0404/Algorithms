"""
Progettazione di Algoritmi – Esame 23 ottobre 2023

Esercizio 1.
G un grafo non-diretto e connesso. Dati due vertici v₁ e v₂, la distanza da v₁ a v₂, scritto dist(v₁, v₂),
è la lunghezza minima di un cammino da v₁ a v₂. Invece, dati due sottoinsiemi di vertici X e Y, la distanza
da X a Y è:
    min dist(x, y) con {x ∈ X, y ∈ Y}.
Si osservi che nel caso in cui X ∩ Y ≠ ∅, dist(X, Y) = 0.
Dare lo pseudocodice di un algoritmo O(|V| + |E|) per trovare dist(X, Y) dati G, X, Y in input.

Esercizio 2.
Dare lo pseudocodice per risolvere il seguente problema: dati n oggetti x₁, x₂, ..., xₙ ognuno di un costo cᵢ
e un valore vᵢ, 1 ≤ i ≤ n, e un vincolo A, trovare il sottoinsieme di x₁, x₂, ..., xₙ di costo minimo con valore
totale al minimo A.

Esercizio 3.
Dato un grafo diretto G con pesi p sugli archi, il peso di un ciclo è la somma dei pesi degli archi. Dare lo
pseudocodice di un algoritmo che prenda in input un grafo diretto con pesi e trovi il ciclo di peso minimo.
Se il grafo non ha cicli, l’algoritmo dovrebbe restituire "INFINITY". L’algoritmo dovrebbe avere complessità
O(m(n+m)logn).

Esercizio 4.
Dato un array di interi positivi A di lunghezza n con:
    - A ordinato,
    - A[i] ≠ A[j] per indici i, j, i ≠ j,
trovare il minimo intero x, x > 0 tale che x ∉ A. Per esempio, dato A = [1, 2, 3, 5, 7, 8, 9] in input,
l’algoritmo dovrebbe restituire "4" come output. L’algoritmo dovrebbe avere complessità O(log n).
"""

import heapq as h
from collections import deque

import networkx as nx

INF = float("inf")


def func4(A):
    l, r = 0, len(A) - 1
    while l <= r:
        mid = (l + r) // 2
        if A[mid] == mid + 1:
            l = mid + 1
        else:
            r = mid - 1
    return l + 1


print(func4([1, 2, 3, 5, 7, 8, 9]))


def func3(g: nx.DiGraph):
    min_cycle = INF
    for u, v in list(g.edges):
        weight_uv = g.edges[u, v]["weight"]
        g.remove_edge(u, v)

        dist = dijkstra(g, v)
        if dist[u] < INF:
            min_cycle = min(min_cycle, dist[u] + weight_uv)

        g.add_edge(u, v, weight=weight_uv)

    return min_cycle if min_cycle < INF else "INFINITY"


def dijkstra(g: nx.DiGraph, src):
    import heapq

    dist = [float("inf")] * len(g)
    dist[src] = 0
    heap = [(0, src)]

    while heap:
        curr_dist, u = heapq.heappop(heap)
        if curr_dist > dist[u]:
            continue
        for v in g[u]:
            w = g.edges[u, v]["weight"]
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))
    return dist


def func1(g: nx.Graph, X: set, Y: set):
    n = len(g)
    dist = [-1] * n  # dist[i] rappresenta la distanza da un qualsiasi nodo di x a i
    queue = deque()
    for x in X:
        dist[x] = 0
        queue.append(x)
    while queue:
        u = queue.popleft()
        for v in g[u]:
            if dist == -1:
                queue.append(v)
                dist[v] = dist[u] + 1
    min_dist = INF
    for y in Y:
        min_dist = min(min_dist, dist[y])
    return min_dist


def func2(c, v, a):
    n = len(c)
    V = sum(v)
    dp = [
        [0 for _ in range(V)] for _ in range(n + 1)
    ]  # dp[i][j] = costo minimo per ottenere un valore j usando al più i primi i oggetti

    for i in range(V):
        dp[0][i] = INF

    dp[0][0] = 0

    for i in range(1, n + 1):
        for j in range(V):
            if v[i - 1] <= j:
                dp[i][j] = min(dp[i - 1][j], c[i - 1] + dp[i - 1][j - v[i - 1]])
            else:
                dp[i][j] = dp[i - 1][j]

    # Trova il costo minimo per ottenere almeno valore a
    min_cost = INF
    for j in range(a, V + 1):
        min_cost = min(min_cost, dp[n][j])

    if min_cost == INF:
        return []  # Non è possibile soddisfare il vincolo

    # Backtracking per ricostruire la soluzione
    solution = []
    j = next(
        j for j in range(V, a - 1, -1) if dp[n][j] == min_cost
    )  # Trova il valore massimo che soddisfa il vincolo
    i = n
    while i > 0 and j > 0:
        if dp[i][j] != dp[i - 1][j]:  # L'oggetto i è stato preso
            solution.append(i - 1)  # Aggiungi l'indice dell'oggetto alla soluzione
            j -= v[i - 1]  # Riduci il valore totale
        i -= 1  # Passa al prossimo oggetto

    return solution


func2([3, 4, 8, 6, 2], [1, 10, 15, 9, 8], 6)
