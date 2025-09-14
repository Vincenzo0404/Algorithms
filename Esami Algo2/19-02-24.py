# Progettazione di Algoritmi – Esame 19 Febbraio 2024

# Esercizio 1
# Per un certo grafo non diretto connesso e pesato G sono stati appena calcolati il minimo albero di copertura T1,
# e l'albero dei cammini minimi T2 dal nodo 1 agli altri nodi di G.
# Si consideri ora il grafo G' ottenuto da G incrementando il costo di ciascun arco di G di una stessa quantità.
# Dimostrare o confutare ciascuna delle seguenti affermazioni:
# a) T1 è un albero di copertura minimo anche per il grafo G'.
# b) T2 è un albero dei cammini minimi con sorgente il nodo 1 anche per il grafo G'.

# Esercizio 2
# Sia A[1,...,n] un array di n interi con n dispari. Sia A ordinato e ogni valore occorre o uno o due volte.
# Dare il pseudocodice di un algoritmo O(log n) che prenda in input l’array A e trova un valore che presenta una sola volta.
# Per esempio, dato il input: A = [1, 2, 2, 5, 7, 9, 9, 10, 10], l’algoritmo può restituire "7" o alternativamente "1".

# Esercizio 3
# Un foglio di un albero è un vertice con un solo vicino.
# Dare lo pseudocodice per un algoritmo che prende in input un albero di n vertici in formato del vettore dei padri
# e restituisce un elenco di tutti le foglie con complessità O(n).

# Esercizio 4
# Una pedina è posizionata sulla casella (1, 1) in alto a sinistra di una scacchiera nxn e mediante una sequenza di mosse tra caselle adiacenti
# deve raggiungere la casella (n, n) in basso a destra.
# Una pedina posizionata sulla generica casella (i, j) ha al più due mosse possibili:
# spostarsi verso il basso nella casella (i + 1, j), posto che i < n, oppure spostarsi verso destra nella casella (i, j + 1), posto che j < n.
# La sequenza di caselle toccate determina un cammino.
# Ogni casella della scacchiera ha un colore c(i, j) che è o rosso o verde.
# Descrivere un algoritmo che in tempo O(n^2) calcola il numero di cammini che passano solamente per caselle rosse e vanno da (1, 1) a (n, n).
