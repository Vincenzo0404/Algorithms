"""questo algoritmo usa la bfs per trovare un ordinamento topolgico"""

from collections import deque


def kahn(g: list[list[int]]):
    n = len(g)
    indeg = [0] * n

    for u in range(n):
        for v in g[u]:
            indeg[v] += 1

    queue = deque([node for node, deg, in enumerate(indeg) if deg == 0])
    sorting = []
    while queue:
        u = queue.popleft()
        sorting.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return sorting
