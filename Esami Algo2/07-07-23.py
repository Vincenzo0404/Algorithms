from collections import deque

import networkx as nx

"""
Progettazione di Algoritmi – Esame 7 luglio 2023

Esercizio 1. Dare lo pseudocodice di un algoritmo O(n+m) che accetta in input un grafo diretto G e un arco (x,y)
e restituisce "YES" in output se esiste un vertice z e un albero di visita T di un DFS partendo da z per il quale
l'arco (x,y) è un arco al indietro. Note bene che z potrebbe essere x oppure y. Dare un argomento giustificando
la correttezza dell’algoritmo.

Esercizio 2. Sia A[1,...,n] un array di n elementi. Un super majority element di A è un elemento che occorre
in almeno 2n/3 posizioni di A (quindi se n = 6, un super majority element deve occorrere almeno 4 = 2/3 x 6 volte
in A; se n = 8, deve occorrere almeno 6 = 2/3 x 8 = 5.333 volte). Assumiamo che gli elementi di A non possono
essere ordinati ma si può calcolare se due elementi sono uguali (per esempio, gli elementi di A potrebbero essere
stringhe). Dare il pseudocodice per un algoritmo O(n log n) che prenda in input un array A e restituisce "YES" se
esiste un super majority element in A.

Esercizio 3. Dare lo pseudocodice di un algoritmo che prende in input un grafo diretto aciclico con vertici
colorato rosso, blu, o verde e due vertici x e y e restituisce "YES" in output se esiste un cammino da x a y con
al minimo un vertice di tutti e tre colori (quindi il cammino dovrebbe avere al minimo un vertice rosso, al minimo
uno blu, e al minimo uno verde). Se un tal cammino non esiste, l'algoritmo restituisce "NO" in output.

Esercizio 4. Dare il pseudocodice di un algoritmo che accetta in input un grafo G non diretto con pesi sugli archi
e un arco (x,y) e restituisce "YES" se esiste un albero di copertura di peso minimo che non contiene l'arco (x,y).
"""

# func 4
""" 
rimuovi (x, y) da G.
prova a costruire un MST. Se la rimozione di e = (x, y) disconnette G allora (x, y) è in tutti gli MST
altrimenti cerca nell'MST l'arco di peso massimo f* nel cammino P da x a y.
Ora consideriamo il ciclo che si formerebbe aggiungendo e: C = P U {e} allora ci sono tre casi:
1) w(e) > w(f*) allora l'arco è risulta essere l'arco più pesante in C dunque per il lemma del ciclo non appare in nessun MST
2) w(e) = w(f*) allora possiamo fare uno scambio senza cambiare il peso dell MST quindi e appare in almeno un MST
3) w(e) < w(f*) allora esiste almeno un arco (ad esempio f*) che pesa di più di e che possiamo rimuovere (ed aggiungere e) per ottenere un MST di peso minore
    quindi includere e riduce sempre il costo per coprire il nodo y, dunque inseriamo l'arco e in tutti gli MST
"""


def func3(g: nx.DiGraph, x, y):
    n = len(g)
    dp = [set() for _ in range(n)]

    # Bitmask iniziale solo con il colore di x
    dp[x].add(1 << g.nodes[x]["color"])

    # Calcola ordinamento topologico con algoritmo di Kahn
    indegree = [0] * n
    for u in g:
        for v in g[u]:
            indegree[v] += 1

    queue = deque([u for u in g if indegree[u] == 0])
    topsort = []

    while queue:
        u = queue.popleft()
        topsort.append(u)
        for v in g[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    # Propagazione bitmask per nodo
    for u in topsort:
        for v in g[u]:
            for mask in dp[u]:
                new_mask = mask | (1 << g.nodes[v]["color"])
                dp[v].add(new_mask)

    # Controlla se esiste almeno un cammino x → y che ha tutti i colori
    return any(mask == 0b111 for mask in dp[y])


def topsort(g: nx.DiGraph, u, l: deque, vis):
    vis[u] = True
    for v in g[u]:
        if not vis[v]:
            topsort(g, v, l, vis)
    l.appendleft(u)


def func2(arr, a, b):
    if a == b:
        return arr[a], 1

    m = (a + b) // 2
    left, c_l = func2(arr, a, m)
    right, c_r = func2(arr, m + 1, b)

    if left == right:
        return left, c_l + c_r

    count_l = sum(1 for i in range(a, b + 1) if arr[i] == left)
    count_r = sum(1 for i in range(a, b + 1) if arr[i] == right)

    if count_l > count_r:
        return left, count_l
    else:
        return right, count_r


def has_super_majority(arr):
    candidate, count = func2(arr, 0, len(arr) - 1)
    return count >= (2 * len(arr)) // 3


def func1(g: nx.DiGraph, x, y):
    """sappiamo che se (x, y) è un arco all'indietro allora sia x che y sono coinvolti in almeno un ciclo in G, dunque per verificarlo ci basta, rimuovere
    l'arco (x, y) e vedere se c'è un percorso alternativo da y->x tramite una bfs/dfs, in tal caso aggiungendo (x, y) si forma un ciclo e quindi (x, y) è
     un arco all'indietro in almeno un albero di visita T"""

    n = len(g)
    g.remove_edge(x, y)
    vis = [False] * n
    queue = deque()
    queue.append(y)
    vis[y] = True
    while queue:
        u = queue.popleft()
        if u == x:
            return True
        for v in g[u]:
            if not vis[v]:
                queue.append(v)
                vis[v] = True
    return False
