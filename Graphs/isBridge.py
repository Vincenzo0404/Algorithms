"""
Il seguente algoritmo determina se un dato arco appartenente ad un grafo non diretto
sia un ponte. L'idea è quella di rimuoverlo dal grafo e far partire una dfs da una delle due estremità
dell'arco. l'arco è un ponte sse l'altra estremità non viene raggiunta dalla dfs

costo: O(n + m)

si può usare questo algoritmo per trovare tutti i ponti in un grafo in costo O(n(n+m))
semplicemente applicando l'algoritmo per tutti quegli archi che non sono all'indietro
"""

import networkx as nx

from dfs import dfs


def isBridge(g: nx.Graph, f: tuple[int, int]) -> bool:
    u, v = f
    g.remove_edge(u, v)
    vis = dfs(g, u)
    return v not in vis
