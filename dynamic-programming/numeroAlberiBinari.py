"""Progettare un algoritmo di com-
plessit`a O(n2) che dato in input un intero positivo n restituisca il numero di
diversi alberi binari aventi n nodi (indipendentemente dagli indici assegnati
ad ogni nodo).
Ad esempio, per n = 1 la risposta deve essere 1 in quanto esiste solo l’albero
formato da una radice mentre per n = 3 sono 5"""

from math import ceil


def func(n: int):
    dp = [0] * (n + 1)  # dp[i] = numero di alberi binari lunghi i

    dp[0] = dp[1] = 1

    for i in range(2, n + 1):
        for j in range(i):
            dp[i] += dp[j] * dp[i - j - 1]

    return dp[-1]


print(func(3))
