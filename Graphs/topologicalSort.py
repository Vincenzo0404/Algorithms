"""seguendo un ordine topologico se mi trovo in un nodo u e analizzo tutti gli archi, tra questi diciamo ho un arco u->v,
allora di u ho già risolto tutte le sue dipendenze (ovverosia ho già processato tutti i suoi predecessori) mentre di v non ho ancora risolto
tutte le sue dipendenze, ad esempio processando l'arco u->v sto completando una dipendenza (di v da u) dunque ripetendo poi questo step
"scegliendo come u" ogni volta il nodo successivo nell'ordine topologico (dopo aver risolto iterato su tutti gli archi dell'u precedente)
risolvo in modo corretto le dipendenze.
Diciamo che analizzare tutti gli archi uscenti da u->v in un dato passo serve a  risolvere le dipendenze che posso risolvere in quel momento
rispettando l'ordinamento topologico poiché una dipendenza u->v posso risolverla solo se u non ha ulteriori dipendenze non risolte,
ma non deve valere lo stesso su v (proprio perché lo sto risolvendo parzialmente in questo passo).
"""

from collections import deque

from Graph import Graph


def dfs_sort(g, u, sorting, vis, in_stack):
    in_stack[u] = True
    vis[u] = True
    for v in g.adj[u]:
        if in_stack[v]:  # trovato un ciclo
            return True
        if not vis[v]:
            cycle = dfs_sort(g, v, sorting, vis, in_stack)
            if (
                cycle == True
            ):  # se delle chiamate ricorsivo hanno trovato un ciclo avverti sopra
                return True
    sorting.appendleft(u)
    in_stack[u] = False
    return False


def topologicalSort(g):
    n = len(g)
    vis = [False] * n
    sorting = deque()
    in_stack = [False] * n
    for x in range(n):
        if not vis[x]:
            if dfs_sort(g, x, sorting, vis, in_stack):
                raise ValueError(
                    "il grafo contiene un ciclo. Topological sort non possibile"
                )
    return sorting


n = 10
while True:
    try:
        g = Graph(n, 0.2, True)
        sorting = topologicalSort(g)
        break
    except ValueError:
        continue
print(sorting)
g.draw()
