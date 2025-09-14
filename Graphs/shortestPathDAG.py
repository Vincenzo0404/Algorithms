"""
E' un algoritmo simil dijkstra ovvero sssp (single source shortest path) che però sfrutta la proprietà del DAG di essere aciclico e diretto
per poter valutare i nodi nell'ordine dato da un ordinamento topologico, così da poter analizzare correttamente tutti i possibili cammini.
Il fatto di essere aciclico consente anche di avere pesi negativi o pari a zero nel grafo.

anche se il nodo source (da cui si voglio conoscere le distanze) non è il primo nel topsort, allora semplicemente le distanze dai nodi precedenti ad esso rimarranno
(correttamente) a infinito mentre solo quelli dopo di lui saranno correttamente aggiornate

il costo dunque è O(n + m)
"""

from collections import deque

import networkx as nx

INF = float("inf")


def sssp_dag(g: nx.DiGraph, source):
    n = len(g)
    l = deque()
    vis = [False] * n
    for i in range(n):
        if not vis[i]:
            tp_sort(g, i, vis, l)

    dist = [INF for _ in range(n)]
    dist[source] = 0

    for u in l:
        for v, attr in g[u].items():
            weight = attr["weight"]
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
    return dist


def tp_sort(g: nx.DiGraph, u, vis, l: deque):
    vis[v] = True
    for v in g[u]:
        if not vis[v]:
            tp_sort(g, v, vis, l)
    l.appendleft(u)
