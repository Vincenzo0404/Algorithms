""". La parrocchia della Croce di Santa Minerva sta organizzando un torneo
per un nuovo gioco dato dalla combinazione di Campana e Salto triplo: Din, Don, Jump!
Il gioco prevede n caselle poste in fila, ciascuna dotata di un punteggio (positivo o negativo).
Partendo dalla prima casella, ogni giocatore può effettuare
un numero arbitrario di salti in avanti. Per ogni casella toccata, il giocatore
riceve il punteggio da essa indicato. Tuttavia, ogni salto ha un vincolo: dopo
aver saltato k caselle, ogni salto successivo dovrà essere di massimo k caselle.
In altre parole, il numero di caselle saltate non può crescere. In particolare,
ogni giocatore `e costretto a toccare la prima e l’ultima casella.
1. Progettare un algoritmo di complessit`a O(n3) che dati in input i punteg-
gi p1, . . . , pn restituisca il punteggio massimo ottenibile da un giocatore
2. `E possibile ridurre il costo di tale algoritmo a O(n2)?"""

import numpy as np

""" O(n^3) """


def func(scores: list[int]):
    n = len(scores)
    # dp[i][k] = massimi punti ottenibli effettuando un salto di k caselle atterrando sulla casella i
    dp = np.full((n, n - 1), -np.inf, dtype=float)
    for i in range(n):
        for k in range(1, n - 1):
            # salto parte da prima della casella iniziale (impossibile)
            if k > i:
                continue
            # sono saltato dalla casella zero e finito nella i
            elif k == i:
                dp[i][k] = scores[0] + scores[i]
            # ho saltato dalla casella i-k
            elif k < i:
                tot = scores[i]  # sicuro prendo i punti della casella i
                m = -np.inf
                # cerco il modo migliore per arrivare alla casella i - k, (posso averlo fatto solo con salti >= a k)
                # cioè con salti di minimo k caselle
                for j in range(k, n):
                    m = max(m, dp[i - k, j])
                dp[i][k] = tot + m
    return max(dp[n - 1, :])


""" O(n^2) """


def func2(scores: list[int]):
    n = len(scores)
    # dp[i][k] = massimi punti ottenibli effettuando un salto di minimo k caselle atterrando sulla casella i
    dp = np.full((n, n - 1), -np.inf, dtype=float)
    for i in range(n):
        # faccio partire k da i per evitare caso impossibile
        for k in range(i, -1):
            if i == k:
                dp[i][k] = scores[0] + scores[i]
            # caso i > k ovvero ho saltato da dopo la casella iniziale facendo un salto pari a k o almeno pari a k+1
            else:
                dp[i][k] = max(scores[i] + dp[i - k, k], dp[i, k + 1])
    return max(dp[n - 1, :])
