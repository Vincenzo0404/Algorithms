"""
Algoritmo di tarjan per trovare tutte le componenti fortemente connesse in un digrafo.

L'idea è quella di sfruttare il concetto di low link value trovando quei nodi per cui il loro tempo
di discovery è uguale al suo low link value. Questo lo controlliamo dopo che il nodo ha finito di visitare tutti i suoi vicini
per essere certi che non abbia eventuali back edge che renderebbero il suo low link minore.
In tal caso, significa che quel nodo è la c radice della componente e quindi tutti i nodi trovati a partire da quello
fanno parte di una componente.
per tenere traccia dei nodi visitati a partire da una possibile c radice, quando iniziamo la dfs manteniamo uno stack di nodi visitati
e una lista per capire quali nodi sono sullo stack.
quando nel backtracking (dopo aver visitato tutti i vicini) troviamo che il nodo corrente ha low link value pari al proprio tempo di discovery
allora poppiamo dallo stack tutti i nodi fino a questo.
Bisogna fare attenzione che tutti i nodi nello stack potrebbero appartenere a componenti differenti,
e rimangono nello stack finché non vengono processati come radici delle rispettive SCC.
"""

from Graph import Graph
from networkx import DiGraph


def findSCC(g: list[list[int]]):
    n = len(g)
    on_stack = [False] * n
    stack = []
    t = [-1] * n
    low = [-1] * n
    c = 0
    scc = []

    def dfs(u):
        nonlocal c
        on_stack[u] = True
        stack.append(u)
        t[u] = c
        low[u] = c
        c += 1
        for v in g[u]:
            if t[v] == -1:
                dfs(v)
                low[u] = min(low[v], low[u])
            elif on_stack[v]:
                low[u] = min(low[u], t[v])
        if t[u] == low[u]:
            component = []
            while stack[-1] != u:
                node = stack.pop()
                on_stack[node] = False
                component.append(node)
            node = stack.pop()
            on_stack[node] = False
            component.append(node)
            scc.append(component)

    for source in range(n):
        if t[source] == -1:
            dfs(source)

    return scc
