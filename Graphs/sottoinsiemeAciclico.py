# Esercizio 3 (max 6)
# Un sottoinsieme X di archi di un grafo diretto è detto aciclico se non esiste un ciclo con archi in X.
# Dare il pseudocodice di un algoritmo che accetta in input un grafo G diretto e restituisce un insieme X aciclico
# di archi di grandezza al minimo |E(G)|/2.

"""L'algoritmo funziona stabilendo un ordinamento dei nodi (in questo caso l'ordinamento va in base all'id del nodo ma poteva anche essere casuale)
quindi l'ordinamento è 0123456789... dopodiché per ogni arco u->v aggiunge classifica gli archi in base a se vanno a sinistra (rispetto all'ordinamento)
ad esempio l'arco 3->1 oppure a destra esempio arco 4->8, dunque questi due set includono tutti gli archi del grafo, e sono necessariamente disgiunti poiché
affinché ci sia un ciclo sarebbe necessario che nello stesso subset ci sia un arco che va a sinistra e uno che va a destra ad esempio 1->3 e 3->1
ma dato che sono disgiunti questo è impossibile.
"""

import numpy as np


def DAGsubset(g: list[list[int]]):

    n = len(g)

    x1 = []
    x2 = []
    for u in range(n):
        for v in g[u]:
            if u < v:
                x1.append((u, v))
            else:
                x2.append((u, v))
    return x1 if len(x1) > len(x2) else x2
