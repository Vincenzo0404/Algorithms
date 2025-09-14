"""Alice e Bob giocano a Cash Dance, un gioco a
turni alternati dove vi sono n monete, ciascuna dotata di un valore, le quali
sono poste in riga. Ad ogni turno il giocatore attuale può scegliere se prendere
una moneta dall’inizio della riga o dalla fine della riga, rimuovendola. Il
punteggio di ogni giocatore `e dato dalla somma dei valori delle proprie monete
rimosse. Inoltre, ogni giocatore `e sempre a conoscenza di tutte le monete
presenti nel gioco.
Progettare un algoritmo di complessit`a O(n2) che dati i valori v1, . . . , vn delle
monete (dove l’i-esima moneta viene prima dell’(i+1)-esima all’interno della
riga) determini il punteggio massimo ottenibile da Alice assumendo che:

• Alice muove per prima
• La strategia di Bob `e quella di minimizzare il punteggio di Alice (infondo
anche lui vuole vincere!)"""

import numpy as np


def func(v: list[int]):
    n = len(v)
    # dp[i][j] = punteggio massimo ottenibile da alice quando m_i a sx e m_j a dx
    dp = np.zeros((n, n), dtype=int)
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if i > j:
                continue
            if i == j:
                dp[i, j] = v[i]
            elif i == j - 1:
                dp[i, j] = max(v[i], v[j])
            else:
                # caso i < j - 1
                sx_choice = v[i] + min(dp[i + 1, j - 1], dp[i + 2, j])
                dx_choice = v[j] + min(dp[i + 1, j - 1], dp[i, j - 2])
                dp[sx_choice, dx_choice]
    return dp[0, n - 1]


func([1, 2, 3, 4, 5])
