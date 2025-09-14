import networkx as nx

from Graph import Graph


def dfs_bridges(
    g: nx.Graph,
    u: int,
    low: list,
    t: list,
    parent: list,
    c: list,
    bridges: list[tuple[int, int]],
):
    c[0] += 1
    t[u] = c[0]
    low[u] = t[u]

    for v in g.adj[u]:
        if t[v] == -1:
            parent[v] = u
            dfs_bridges(g, v, low, t, parent, c, bridges)
            low[u] = min(
                low[u], low[v]
            )  # voglio vedere se da v (o dai suoi discendenti) si può tornare indietro a u on un suo antenato tramite un back edge
            # se sì il valore di low[v] sarà basso e lo voglio propagare verso l'alto
            if low[v] > t[u]:
                bridges.append((u, v))
                # se è verificata questa condizione significa che da v (e dai suoi discendenti) non si può tornare a u o ai suoi antenati
                # tramite backedge quindi se tolgo (u, v) il grafo si spezza
        elif parent[u] != v:
            low[u] = min(
                low[u], t[v]
            )  # usiamo t[v] e non low[v] perché low[v] portebbe considerare nodi che non sono antenati di u


def find_bridges(g: nx.Graph):
    n = len(g)
    low, t, parent = [[-1] * n for _ in range(3)]
    c = [0]
    bridges = []

    for x in range(n):
        if t[x] == -1:
            parent[x] = x
            dfs_bridges(g, x, low, t, parent, c, bridges)

    return bridges


n = 7
g = Graph(n, seed=1)
print(find_bridges(g))
g.draw()
