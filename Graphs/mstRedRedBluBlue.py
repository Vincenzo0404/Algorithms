"""
(ARCHI ROSSO-ROSSO E BLU-BLU MINIMI)

Dato un grafo connesso non diretto G, con vertici colorati di rosso o blu, trovare un albero di copertura
che minimizzi il numero di archi che collegano due vertici dello stesso colore (rosso-rosso o blu-blu).

Formato d’ingresso per la funzione:
- n: int — numero di vertici (1..n)
- edges: list[tuple[int, int]] — lista di archi non orientati (u, v)
- colors: list[str] — lista di lunghezza n, colors[i] ∈ {"rosso", "blu"}

Valore di ritorno:
- list[tuple[int, int]] — archi dell’albero di copertura che minimizza il numero di archi tra nodi dello stesso colore

Nome classico: Variante del Minimum Spanning Tree con pesi binari basati su proprietà dei nodi.
"""

import heapq
from typing import List, Tuple


class IndexedPQ:
    def __init__(self, n):
        self.heap = []
        self.pos = {}  # nodo -> posizione nel heap
        self.keys = [float("inf")] * n

    def push(self, node, key):
        if key < self.keys[node]:
            self.keys[node] = key
            heapq.heappush(self.heap, (key, node))

    def pop(self):
        while self.heap:
            key, node = heapq.heappop(self.heap)
            if key == self.keys[node]:
                return node, key
        return None, None

    def empty(self):
        return not self.heap


def mst_min_same_color(
    n: int, edges: List[Tuple[int, int]], colors: List[str]
) -> List[Tuple[int, int]]:
    g = [[] for _ in range(n)]
    for u, v in edges:
        u -= 1
        v -= 1
        weight = 0 if colors[u] != colors[v] else 1
        g[u].append((v, weight))
        g[v].append((u, weight))

    in_mst = [False] * n
    parent = [-1] * n
    ipq = IndexedPQ(n)
    ipq.push(0, 0)

    while not ipq.empty():
        u, _ = ipq.pop()
        if u is None:
            continue
        if in_mst[u]:
            continue
        in_mst[u] = True
        for v, w in g[u]:
            if not in_mst[v] and w < ipq.keys[v]:
                parent[v] = u
                ipq.push(v, w)

    mst_edges = []
    for v in range(1, n):
        if parent[v] != -1:
            mst_edges.append((parent[v] + 1, v + 1))
    return mst_edges
