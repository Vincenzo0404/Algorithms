from collections import deque

import networkx as nx
from networkx import DiGraph


def sub_dist(X: set[int], Y: set[int], g: DiGraph):
    if X.intersection(Y):
        return 0

    n = len(g)
    dist = [-1] * n
    queue = deque()

    for x in X:
        queue.append(x)
        dist[x] = 0
    while queue:
        u = queue.popleft()
        for v in g[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)
    m = -1
    for y in Y:
        if dist[y] < m:
            m = dist[y]
    return m


G = nx.DiGraph()
G.add_edges_from([(0, 1), (1, 2), (2, 3)])
print(sub_dist({0}, {3}, G))  # Output: 3
print(sub_dist({0}, {0}, G))  # Output: 0
print(sub_dist({3}, {0}, G))  # Output: inf
