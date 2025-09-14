from collections import deque

import networkx as nx

""" Dato un grafo G e un vertice x ∈ V (G), per ogni vertice y ∈ V (G) vogliamo trovare il
numero di cammini di lunghezza minima tale che x → y """


def shortest_paths(g: nx.Graph, x: int):
    n = len(g)
    queue = deque()
    queue.append(x)
    dist = [-1] * n
    dist[x] = 0
    paths = [0] * n
    paths[x] = 1
    while queue:
        u = queue.popleft()
        for v in g[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                paths[v] = paths[u]
                queue.append(v)
            elif dist[v] == dist[u] + 1:
                paths[v] += paths[u]

    return paths


def run_tests(f, tests):
    for i, (args, expected) in enumerate(tests, 1):
        result = f(*args)
        print(f"Test {i} - Input: {args}")
        print(f"  Result:   {result}")
        print(f"  Expected: {expected}")
        print()


G1 = nx.Graph()
G1.add_edges_from([(0, 1), (1, 2), (2, 3)])

tests = [
    ((G1, 0), {0: 1, 1: 1, 2: 1, 3: 1}),  # dizionario nodi:numero cammini
    # altri test qui...
]

run_tests(shortest_paths, tests)
