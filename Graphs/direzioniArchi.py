from collections import defaultdict, deque

""" Sia ( G = (V, E) ) un grafo con archi sia diretti che non diretti. Assumiamo che ( G ) non contenga cicli diretti.
Descrivere un algoritmo che assegna una direzione agli archi non diretti di ( G ) in modo da ottenere un grafo diretto ( G' )
privo di cicli. Dare lo pseudocodice e analizzare la complessità dell’algoritmo proposto. """


def orient_undirected_edges(n, directed_edges, undirected_edges):
    """
    n: numero di nodi, nodi numerati da 0 a n-1
    directed_edges: lista di tuple (u, v) già dirette
    undirected_edges: lista di tuple (u, v) non dirette
    Restituisce:
        directed_edges_completo: lista di tutti gli archi diretti, compresi quelli non diretti orientati
    """

    # 1. Costruisci grafo solo con archi già diretti
    graph = defaultdict(list)
    in_deg = [0] * n
    for u, v in directed_edges:
        graph[u].append(v)
        in_deg[v] += 1

    # 2. Topological sort (Kahn)
    topo = []
    queue = deque([i for i in range(n) if in_deg[i] == 0])

    while queue:
        u = queue.popleft()
        topo.append(u)
        for v in graph[u]:
            in_deg[v] -= 1
            if in_deg[v] == 0:
                queue.append(v)

    if len(topo) != n:
        raise ValueError("Il grafo diretto iniziale contiene un ciclo diretto!")

    # 3. Mappa posizioni dei nodi nell'ordinamento topologico
    pos = {node: i for i, node in enumerate(topo)}

    # 4. Orienta archi non diretti secondo topo
    directed_edges_complete = directed_edges.copy()
    for u, v in undirected_edges:
        if pos[u] < pos[v]:
            directed_edges_complete.append((u, v))
        else:
            directed_edges_complete.append((v, u))

    return directed_edges_complete


# --- Esempio ---
n = 4
directed_edges = [(0, 1), (1, 2)]
undirected_edges = [(2, 3), (0, 3)]

result = orient_undirected_edges(n, directed_edges, undirected_edges)
print("Archi diretti finali:", result)
