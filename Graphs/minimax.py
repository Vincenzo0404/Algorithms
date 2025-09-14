"""Si vuole trovare l'arco con minimo peso massimo tra tutti i cammini da x -> y


il costo è quello di una semplice dfs ovvero O(n + m)
"""

INF = float("inf")


def minimax(g, x, y):
    minimax = [INF]
    vis = [False] * len(g)
    dfs(g, x, y, minimax, -INF, vis)

    return minimax


def dfs(g, u, y, minimax, max_so_far, vis):
    vis[u] = True
    for v, w in g[u]:
        max_so_far = max(max_so_far, w)
        if v == y:
            minimax[0] = min(minimax[0], max_so_far)
        if not vis[v]:
            dfs(g, v, y, minimax, max_so_far, vis)
