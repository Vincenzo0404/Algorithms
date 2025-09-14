# Progettazione di Algoritmi – Esame 14 settembre 2015

# Esercizio 1 (max 6)
# Dato un albero di n nodi rappresentato tramite il vettore P dei padri (per convenzione il padre del nodo radice è il nodo stesso)
# e due nodi dell’albero u e v, dare lo pseudocodice di un algoritmo che in tempo O(n) calcola la distanza tra u e v nell’albero.
# Ad esempio per P=[-1,2,2,1,2,4,3,3], u=3 e v=5 deve restituire 2, mentre u=3 e v=6 deve restituire 1.


def distanza(P, u, v):
    # Calcola profondità dei nodi
    def profondità(P, x):
        d = 0
        while P[x] != x:  # radice ha padre se stesso
            x = P[x]
            d += 1
        return d

    du = profondità(P, u)
    dv = profondità(P, v)

    # Trova LCA
    # Porta i nodi alla stessa profondità
    x, y = u, v
    while du > dv:
        x = P[x]
        du -= 1
    while dv > du:
        y = P[y]
        dv -= 1

    # Risali insieme fino a trovare LCA
    while x != y:
        x = P[x]
        y = P[y]

    dLCA = profondità(P, x)

    # distanza(u,v) = du + dv - 2*dLCA
    return profondità(P, u) + profondità(P, v) - 2 * dLCA


# Esercizio 2 (max 7)
# Dato monete con valore 1, 5, 10, 25, dare il pseudocodice per un algoritmo greedy che dà il resto per un valore N
# usando il numero minimo di monete. Dare la dimostrazione della correttezza dell’algoritmo.
# Dare un esempio di possibile input N per cui l’algoritmo greedy non funziona – quindi l’algoritmo non dà il resto usando il numero minimo di monete.


# Esercizio 3 (max 8)
# Sia A[1,...,n] un array di n elementi ordinato (quindi A[1] ≤ A[2] ≤ ... ≤ A[n]).
# Dare il pseudocodice per un algoritmo con complessità O(log n) che prenda in input l’array A e un valore x
# e restituisca il numero di occorrenze di x in A.
# Per esempio, se A = [1, 2, 2, 2, 3, 4, 5] e x = 2, deve restituire 3.
# Se x = 4, deve restituire 1. Se x = 6, deve restituire 0.


def func3(A, x):
    n = len(A)
    a, b = 0, len(A) - 1
    ma = A[-1]
    mi = A[0]
    if x > ma or x < mi:
        return 0
    last = 0
    # cerco l'ultima occorrenza
    while a <= b:
        m = (a + b) // 2
        if A[m] == x and (m == n - 1 or (m < n - 1 and A[m + 1] > A[m])):
            last = m
            break
        elif A[m] > x:
            b = m - 1
        else:
            a = m + 1

    a, b = 0, n - 1
    # cerco la prima occorrenza
    first = -1
    while a <= b:
        m = (a + b) // 2
        if A[m] == x and (m == 0 or (m > 0 and A[m - 1] < A[m])):
            first = m
            break
        elif x <= A[m]:
            b = m - 1
        else:
            a = m + 1
    return last - first + 1


a = [1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 4, 5]
print(func3(a, 3))


# Esercizio 4 (max 9)
# Sia A[1,...,n] un array di interi, con valori da 0 a k (quindi 0 ≤ A[i] ≤ k per ogni indice i).
# Dare il pseudocodice di un algoritmo che trova una partizione (X, Y) dell’insieme {1,...,n} tale che:
# 1. X ∪ Y = {1,...,n}, X ∩ Y = ∅
# 2. somma degli elementi di X = somma degli elementi di Y.
# Per esempio, se A = [1, 2, 3, 4], una soluzione ottimale con somma uguale è X = {1, 3}, Y = {2, 4}.
# Se A = [1, 2, 3], non esiste una soluzione ottimale con somma
