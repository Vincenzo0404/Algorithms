from Graph import Graph


def dfs_cycle(g, u, parent, vis, c, t, T, cycle):

    vis[u] = 1
    c[0] += 1
    t[u] = c[0]
    for v in g.adj[u]:
        if (
            cycle == []
        ):  # controllo se ancora non ho trovato niente PRIMA di effettuare la chiamata ricorsiva
            if t[v] == 0:
                parent[v] = u
                dfs_cycle(g, v, parent, vis, c, t, T, cycle)
            elif T[v] == 0 and (
                g.is_directed() or parent[u] != v
            ):  # se T[v] è 0 allora perforza non è ancora stato chiuso alla visita di u
                # se la condizione è vera ho trovato un arco all indietro e quindi un ciclo
                a = u
                while a != v:  # ripercorro il ciclo al contrario
                    cycle.append(a)
                    a = parent[a]
                cycle.append(v)

    T[u] = c[0]


def findCycle(g):
    n = len(g)
    t, T, vis = [[0] * n for _ in range(3)]
    parent = [-1] * n
    c = [0]
    cycle = []
    for u in range(
        len(g)
    ):  # faccio partire la dfs per tutti quei nodi che non ho ancora visitato per coprire i casi in cui ci sono componenti disconesse
        if cycle == [] and not vis[u]:
            dfs_cycle(g, u, parent, vis, c, t, T, cycle)
    return cycle


n = 7
g = Graph(n, seed=4, directed=False, edge_prob=0.23)
cycle = findCycle(g)
print(cycle)
g.draw()
