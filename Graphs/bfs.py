from collections import deque

""" 
algoritmo BFS classico.

sfruttando il vettore parent posso risalirlo per trovare i cammini di lunghezza minima, dato che il peso di ogni arco è lo stesso
"""


def bfs(g, x):
    n = len(g)
    queue = deque()
    queue.append(x)
    parent, dist = [[-1] * n for _ in range(2)]
    dist[x] = 0
    while queue:
        u = queue.popleft()
        for v in g.adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                parent[v] = u
                print(v)
                queue.append(v)
