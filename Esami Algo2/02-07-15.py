"""Prima Parte
Esercizio 1 (max 8)
Per un grafo diretto G, diciamo che un arco (u, v) è interno se u e v appartengono alla stessa componente fortemente connessa e altrimenti diciamo che è esterno.
Rispondere in relazione ad una qualsiasi DFS, rispettivamente alle seguenti domande:

Un arco in avanti può essere interno?
Un arco in avanti può essere esterno?
Un arco di ritorno può essere interno?
Un arco di ritorno può essere esterno?
Per ognuna, in caso affermativo dare un esempio e altrimenti dimostrare l’impossibilità.

Esercizio 2 (max 6)
Dato un grafo diretto G con pesi sugli archi, il peso di un ciclo è la somma dei pesi degli archi.
Dare lo pseudocodice di un algoritmo che prenda in input un grafo diretto con pesi e trovi il ciclo di peso minimo.
Se il grafo non contiene cicli, l’algoritmo deve restituire INFINITY.
La complessità dell’algoritmo dovrebbe essere O(m * n * log n).

Esercizio 3 (max 6)
Dato un array A[i] ordinato di numeri reali (quindi A[1] <= A[2] <= ... <= A[n]), dare lo pseudocodice per un algoritmo
per trovare un insieme di cardinalità minima di intervalli di lunghezza 1 (quindi intervalli del tipo [x, x+1])
che contengono tutti gli elementi A[i].
Per esempio, dato A = [1.1, 2, 2.05, 3], una soluzione sarebbe [1.1, 2], [2.1, 3].
La complessità dell’algoritmo dovrebbe essere O(n).

Seconda Parte
Esercizio 4 (max 10)
Un elemento A[i] di un array A di lunghezza n è detto local min se A[i-1] >= A[i] <= A[i+1].
L’elemento A[1] è un local min se A[1] <= A[2] e similmente, A[n] è un local min se A[n-1] >= A[n].
Se n = 1, A[1] è un local min per definizione.
Per esempio, se A = [5, 6, 5, 7, 8], allora i local min sono A[1] = 5 e A[3] = 5.

Dimostrare che se A[n] >= A[n-1] allora A[n-1] è un local min di A[1, ..., n], allora A[i] è un local min di A[1, ..., n].
Dare lo pseudocodice di un algoritmo che prenda in input l’array A e trovi un local min in complessità O(log n).



Esercizio 5 (max 10)
Ricorda che una passeggiata in un grafo diretto è un cammino che potrebbe ripetere i vertici e gli archi.
Dare lo pseudocodice di un algoritmo che prenda in input un grafo diretto G, due vertici u e v, e restituisca il numero di
passeggiate distinte di lunghezza al massimo k da u a v.
L’algoritmo dovrebbe avere complessità"""

""" esercizio1
1) si ad esempio a->b->c->a se c'è l'arco a->c questo è in avanti e a, c appartengono alo stesso scc
2) si, date due scc A e B se sono connesse da due archi tali che da A->B allora uno di questi due è in avanti (se partono dallo stesso nodo di A)
3) si basta pensare ad un ciclo qualunque
4) no, se un arco di ritorno connette due scc diverse allora vuol dire che necessariamente posso
    tornare ad A ma dato che da A sono potuto andare a B significa che in realtà A e B sono la stessa scc
 """


def func4(arr):
    a, b = 0, len(arr) - 1
    if b - a + 1 == 1:
        return arr[0]
    if arr[0] <= arr[1]:
        return arr[0]
    if arr[b - 1] >= arr[b]:
        return arr[b]

    while a <= b:
        m = (a + b) // 2

        if arr[m] <= arr[+1] and arr[m] <= arr[m - 1]:
            return arr[m]
        elif arr[m - 1] >= arr[m]:
            a = m + 1
        else:
            b = m - 1
    return arr[b]


def func3(arr):
    covered = -float("inf")
    sol = []
    for num in arr:
        if num > covered:
            covered = num + 1
            sol.append((num, covered))
    return sol


print(func4([3, 2, 1, 0, 1, 2, 3, 4]))
