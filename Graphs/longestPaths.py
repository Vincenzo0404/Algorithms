# Il problema del single source longest path ha soluzioni diverse in base al tipo di grafo


"""
DAG con pesi positivi o negativi

Complessità: O(V + E)

Spiegazione: In un DAG ogni cammino è finito e non ciclico, quindi si può risolvere con DP lungo la topological order.

Algoritmo:

    Esegui una topological sort dei nodi.

    Inizializza dp[u] = -∞ per tutti i nodi (o 0 se si considera cammino di lunghezza 0).

    Scorri i nodi nell’ordine topologico: per ogni arco (u → v), fai dp[v] = max(dp[v], dp[u] + peso(u,v)).

    Il massimo tra tutti i dp[u] è il peso del cammino massimo.

"""


def sslpDAG(g: list[list[tuple[int, int]]], source) -> int:
    n = len(g)
    sorting = topsort(g)
    dist = [-float("inf") for _ in range(n)]
    predecessor = [-1] * n
    predecessor[source] = source

    dist[source] = 0

    for u in sorting:
        for v, w in g[u]:
            new_dist = dist[u] + w
            if new_dist > dist[v]:
                dist[v] = new_dist
                predecessor[v] = u

    return int(max(dist))


def topsort(g) -> list[int]:
    n = len(g)
    result = []
    vis = [False] * n

    def tsort(g, u):
        vis[u] = True
        for v, _ in g[u]:
            if not vis[v]:
                tsort(g, v)
        result.append(u)

    for root in range(n):
        if not vis[root]:
            tsort(g, root)
    return result[::-1]


""" Albero (grafo aciclico non orientato, pesi positivi)

Tipo di caso: albero (grafo connesso e aciclico), pesi positivi.

Difficoltà: polinomiale, lineare.

Spiegazione: Il cammino di peso massimo è il diametro dell’albero.

Algoritmo: “doppio BFS/DFS”:

Parti da un nodo arbitrario e trova il nodo più lontano u.

Parti da u e trova il nodo più lontano v.

Il cammino tra u e v è il longest path.

Complessità: O(V + E) """


"""
. Grafo generale (ciclico) con pesi positivi

Tipo di caso: grafo qualsiasi, pesi positivi, possono esserci cicli.

Difficoltà: NP-hard.

Spiegazione: In presenza di cicli, il longest path può contenere più volte gli stessi nodi se non impedito, o equivalere a trovare un Hamiltonian path. Non esiste algoritmo polinomiale noto.

Strategie:

Backtracking/DFS con pruning

Branch & Bound

Approcci euristici o algoritmi esponenziali per grafi piccoli

"""
""" 
Grafo generale (ciclico) con pesi sia negativi che positivi

Tipo di caso: grafo qualsiasi, pesi arbitrari, cicli possibili.

Difficoltà: NP-hard.

Spiegazione: Anche in questo caso il problema è equivalente a una variante dell’Hamiltonian path ponderato. Non c’è soluzione polinomiale nota.

Strategie: come nel caso 1, approcci esponenziali o euristici. """
