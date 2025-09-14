"""
Dato in input un grafo G con nodi verdi o rossi, e un nodo sorgente x, determinare per ogni nodo y tale che x->y il cammino che minimizza
il numero di nodi verdi necessari a raggiungere y.

L'idea è usare dijkstra e considerare il peso di un arco x->y pari a 1 se y è verde, 0 se rosso.
il costo è dunque O((n+m)log(n))

alternativamente si può risolvere con una 0-1 bfs
"""

import heapq
from collections import deque

import numpy as np


def dijkstra(g: list[tuple[int, list[int]]], source: int):
    n = len(g)
    dist = np.full(n, np.inf, dtype=float)
    parent = np.full(n, -1, dtype=int)

    source_color = g[source][0]
    dist[source] = source_color
    parent[source] = -1
    q = []
    heapq.heappush(q, [source_color, source])

    while q:
        u_dist, u = heapq.heappop(q)
        if dist[u] < u_dist:
            continue

        for v in g[u][1]:
            v_color = g[v][0]
            if dist[u] + v_color < dist[v]:
                dist[v] = dist[u] + v_color
                parent[v] = u
                heapq.heappush(q, [dist[v], v])
    return dist, parent


def zero_one_bfs(graph, source):
    """
    graph: lista di adiacenza, graph[u] = [(v, w), ...] con w in {0,1}
    source: nodo sorgente
    """
    n = len(graph)
    dist = [float("inf")] * n
    dist[source] = 0

    dq = deque([source])

    while dq:
        u = dq.popleft()
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if w == 0:
                    dq.appendleft(v)  # priorità massima
                else:
                    dq.append(v)  # priorità normale

    return dist
