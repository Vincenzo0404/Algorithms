from Graph import Graph


def classifyDirectEdges(g, x):
    n = len(g)
    t, T, vis = [[0] * n for _ in range(3)]
    parent = [-1] * n
    stack = [x]
    back, front, cross = [[] for _ in range(3)]
    c = 1
    vis[x] = 1
    t[x] = c
    while stack:
        u = stack[-1]
        while g.ol[u]:
            v = g.ol[u].pop()
            if not vis[v]:
                print(v)
                c += 1
                vis[v] = 1
                parent[v] = u
                stack.append(v)
                t[v] = c
                break
        if u == stack[-1]:
            stack.pop()
            T[u] = c

    for v in range(n):
        for u in g.inl[v]:
            if parent[v] != u:  # considero solo archi non usati dalla dfs
                if t[u] <= t[v] <= T[v] <= T[u]:
                    front.append((u, v))
                elif t[v] <= t[u] <= T[u] <= T[v]:
                    back.append((u, v))
                else:
                    cross.append((u, v))
    return vis, back, front, cross, parent


g = Graph(7, seed=1, directed=True, edge_prob=0.23)
vis, back, front, cross, parent = classifyDirectEdges(g, 3)
print(
    f"vis : {vis}\nback : {back}\nfront : {front}\ncross : {cross}\nparent : {parent}"
)
g.draw()
