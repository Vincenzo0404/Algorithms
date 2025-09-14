"""vogliamo trovare un algoritmo in grado di calcolare il single source shortest path anche in presenza di pesi negativi.
Tuttavia, a differenza dell’algoritmo del Longest Path, vogliamo che il grafo dato in input
non sia necessariamente un DAG, ma solamente che esso non abbia alcun ciclo di peso negativo.

L'algoritmo rilassa tutti gli archi esattamente n - 1 volte perché stiamo cercando i cammini più corti dalla sorgente a qualsiasi altro nodo
(max n - 1 archi per raggiungere qualsiasi nodo raggiungibile)
e dato che vogliamo quelli più corti sicuramente non consideriamo cicli di peso positivo (cioè percorsi più lunghi di n - 1 con peso positivo)
quindi non ci serve iterare più di n-1 volte
mentre i cicli a peso negativo li gestiamo con la seconda passata.

Infatti se dopo n-1 iterazioni riesco ancora a migliorare qualche distanza allora esiste un ciclo negativo perché stiamo considerando cammini di lunghezza n
e quindi sicuramente siamo entrati in almeno un ciclo negativo

costo : O(nm)
"""

import networkx as nx

INF = float("inf")


def bellman_ford(g: nx.DiGraph, source):
    n = len(g)
    dist = [INF] * n

    dist[source] = 0

    for i in range(n - 1):
        for u, v, w in g:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    for i in range(n - 1):
        for u, v, w in g:
            if dist[u] + w < dist[v]:
                dist[v] = -INF

    return dist
