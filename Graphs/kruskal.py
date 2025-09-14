import networkx as nx

from Graph import Graph
from unionFind import UnionFind

""" 
Algoritmo di Kruskal per trovare un mst, tramite la struttura dati in union find.

Questo è un algoritmo greedy. Ordina gli archi per peso e sfrutta lo union find per evitare di considerare archi la cui aggiunta comporta la creazione di un ciclo
ovvero quando l'arco coinvolge due nodi che appartengono allo stesso gruppo. Se invece i due nodi appartengono a gruppi diversi, i due componenti vengono uniti.

costo: 
    O(E log E) per ordinare gli archi 
    O(E α(V))  per union e find
    complessità finale : O(E log E)
"""


def kruskal(g: nx.Graph):
    n = len(g)
    union = UnionFind(n)
    edges = sorted(g.edges(data=True), key=lambda x: x[2]["weight"])
    mst = []
    for u, v, d in edges:
        if not union.connected(u, v):  # avoiding back edges
            mst.append((u, v))
            union.unify(u, v)
            print(f"{u} - {v}\n")
    return mst


g = Graph(8, seed=1, weighted=True)
print(kruskal(g))

g.draw()
