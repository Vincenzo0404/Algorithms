"""
Esercizio 1 (max 5)
Sia ( G ) un grafo diretto con pesi positivi sugli archi. Descrivere un algoritmo per trovare un cammino di costo minimo tra
due vertici ( u ) e ( v ) in ( G ), supponendo di avere un "Jolly" che ci permette di trasformare il peso di un singolo arco
in ( 0 ). La complessità richiesta è ( O(V log V + E) ).

Esercizio 2 (max 5)
Sia ( G = (V, E) ) un grafo con archi sia diretti che non diretti. Assumiamo che ( G ) non contenga cicli diretti.
Descrivere un algoritmo che assegna una direzione agli archi non diretti di ( G ) in modo da ottenere un grafo diretto ( G' )
privo di cicli. Dare lo pseudocodice e analizzare la complessità dell’algoritmo proposto.

calcolo topological sort del grafo considerando solo gli archi non diretti O(n + m)
visito il grafo in ordine topologico e per ogni arco indiretto u-v O(n + m)
    se u viene prima di v nell'ordinamento allora lo oriento come u->v O(1) se creo una struttura che mi dice per ogni nodo la sua posizione nell'ordinamento
    altrimenti lo oriento come v->u
complessità totale O(n+m)


Esercizio 3 (max 5)
State percorrendo una strada lunga ( L ) km con una fiaccola accesa. La fiaccola resta accesa per ( t ) minuti e voi
viaggiate a velocità costante di ( 1 ) km orario. Il vostro scopo è di percorrere la strada (partendo dal km ( 0 ) e finendo al km ( L ))
senza che la fiaccola si spenga. Lungo la strada ci sono ( m ) punti di sosta in cui potete riaccendere la fiaccola.
Le posizioni dei punti di sosta sono date da un vettore ( D[1,...,  m] ). Progettare un algoritmo greedy che minimizzi il numero di soste.
Scrivere lo pseudocodice e dimostrare la correttezza.

Esercizio 4 (max 5)
Supponiamo che le quotazioni in borsa di un'azienda durante ( n ) giorni siano immagazzinate in un array ( A ) di interi.
Supponiamo che le quotazioni tra il primo e l'ultimo giorno siano salite. Dimostrare che esiste un ( 1 <= i < n ) tale che ( A[i] < A[i+1] ).
Descrivere un algoritmo Divide et Impera che prenda in input un array ( A ) e trovi un indice tale che ( A[i] < A[i+1] ).
La complessità deve essere ( O(log n) ).

Esercizio 5 (max 5)
A un girone di un torneo potete scegliere tra ( n ) avversari, l’avversario ( i ) vale ( P[i] ) punti e richiede uno sforzo ( S[i] ).
Descrivere e dare lo pseudocodice di un algoritmo di Programmazione Dinamica che, presi in input ( P[i] ), ( S[i] ), e un valore ( Q )
sufficiente per qualificarsi, dà in output un sottoinsieme di avversari che permette di qualificarsi con sforzo minimo.
Analizzarne la complessità.

Esercizio 6 (max 5)
State percorrendo una strada lunga ( L ) km con una fiaccola accesa. La fiaccola resta accesa per ( t ) minuti e voi viaggiate a
velocità costante di ( 1 ) km orario. Il vostro scopo è di percorrere la strada (entrando al km ( 0 ) e uscendo al km ( L ))
senza che la fiaccola si spenga. Lungo la strada ci sono ( m ) punti di sosta in cui potete riaccendere la fiaccola.
Il costo per riaccendere la fiaccola alla stazione ( i ) è ( C[i] ). Le distanze tra le stazioni sono date da un vettore ( D[1, ..., m] ).
Progettare e dare lo pseudocodice di un algoritmo di Programmazione Dinamica che calcoli il costo minimo del viaggio. Analizzarne la complessità.

"""
