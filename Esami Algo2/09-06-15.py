# Progettazione di Algoritmi – Esame 9 giugno 2015

# Prima Parte

# Esercizio 1 (max 6)
# Sia T un albero BFS di un grafo G con radice x assumiamo che G ha almeno un ciclo.
# T può essere prodotto da un DFS con la stessa radice x? Motivare bene la risposta.
# (Suggerimento – considerare gli archi di ritorno in T e quale ruolo avrebbero in un DFS del grafo).

"""in generale se G contiene un ciclo, bfs e dfs non possono mai dare lo stesso albero di visita in quanto la bfs esplora il ciclo in profondità mentre
la bfs in ampiezza. In pratica l'arco di ritorno del ciclo sarà invece usato dalla bfs per visitare il nodo adiacente dal nodo di partenza del ciclo.
"""


# Esercizio 2 (max 8)
# Dare il pseudocodice di un algoritmo che accetta in input un grafo G non diretto con pesi sugli archi
# e restituisce un albero di copertura di peso massimo. Dimostrare la correttezza dell’algoritmo e la complessità.


# Esercizio 3 (max 6)
# Un sottoinsieme X di archi di un grafo diretto è detto aciclico se non esiste un ciclo con archi in X.
# Dare il pseudocodice di un algoritmo che accetta in input un grafo G diretto e restituisce un insieme X aciclico
# di archi di grandezza al minimo |E(G)|/2.

"""vedi Graphs/sottoinsiemeAciclico """

# Seconda Parte

# Esercizio 4 (max 6)
# Sia A[1,...,n] un array di n elementi. Un majority element di A è un elemento che occorre in più di n/2 posizioni di A
# (quindi se n = 6, n/2 = 3, un majority element deve occorrere al minimo 4 volte in A).
# Assumiamo che gli elementi di A non possono essere ordinati ma si può calcolare se due elementi sono uguali
# (per esempio, gli elementi di A potrebbero essere stringhe).
# Dare il pseudocodice di un algoritmo O(n log n) che prenda in input un array A e restituisce "YES" se esiste un majority element in A.


# Esercizio 5 (max 8)
# Sia A[1,...,n] un array di interi, con valori da 0 a k (quindi 0 ≤ A[i] ≤ k per ogni indice i).
# Dare il pseudocodice di un algoritmo che trova una partizione (X, Y) dell’insieme {1,...,n} tale che:
# 1. X ∪ Y = {1,...,n}, X ∩ Y = ∅
# 2. somma degli elementi di X = somma degli elementi di Y.
# Per esempio, se A = [1, 2, 3, 4], una soluzione ottimale con somma uguale è X = {1, 3}, Y = {2, 4}.
# Se A = [1, 2, 3], non esiste una soluzione ottimale con somma uguale.

# Esercizio 6 (max 6)
# Sia S ⊆ {0, 1}* insieme delle stringhe che rappresentano tutte le macchine di Turing che si fermano su ogni input codificato.
# Sia la funzione f: {0, 1}* → S biunivoca e computabile in tempo O(n^2).
# Dare il pseudocodice di f(x) e la codifica di una macchina che accetta in input x e riconosce se x è ben definibile e indicibile.
