from Graph import Graph


def dfs(g, x):
    n = len(g)
    vis = [0] * n
    stack = [x]
    vis[x] = 1
    while stack != []:
        u = stack[-1]
        while g.adjl[u] != []:
            z = g.adjl[u].pop()
            if not vis[z]:
                stack.append(z)
                vis[z] = 1
                print(z)
                break  # il break consente di effettuare la discesa immediata come per la dfs ricorsiva
        if u == stack[-1]:
            stack.pop()  # se ho consumato tutti i vicini fai backtracking
    return vis


def dfs_rec(g, x, vis):
    print(x)
    vis[x] = 1
    for v in g.adjl[x]:
        if not vis[v]:
            dfs_rec(g, v, vis)
    return vis


n = 10
g = Graph(n, seed=3)
print(dfs_rec(g, 3, vis=[0] * n))
g.draw()
