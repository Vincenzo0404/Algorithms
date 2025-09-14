"""Esercizio 4.13 (Tre operazioni). Progettare un algoritmo di tempo O(n)
che dato un intero n, con n ≥ 2, vogliamo contare il numero di modi in
cui `e possibile ottenere n partendo dal numero 2 ed applicando una serie di
operazioni scelte tra: incrementare di 1 il valore precedente, raddoppiare il
valore precedente, triplicare il valore precedente.
Ad esempio, per n = 10 l’output dovr`a essere 9 in quanto abbiamo le seguenti
serie di mosse:
(2, 3, 4, 5, 6, 7, 8, 9, 10) (2, 3, 4, 5, 10) (2, 3, 4, 8, 9, 10)
(2, 3, 6, 7, 8, 9, 10) (2, 3, 9, 10) (2, 4, 5, 10)
(2, 4, 5, 6, 7, 8, 9, 10) (2, 4, 8, 9, 10) (2, 6, 7, 8, 9, 10)
il problema può esser visto come il numero di percorsi su un grafo
"""


def func(n: int):
    dp = [0] * (
        n + 1
    )  # dp[i] = numero di modi di ottenere il numero i usando le 3 operazioni

    dp[2] = 1

    for i in range(2, n):
        for num in [i + 1, 2 * i, 3 * i]:
            if num <= n:
                dp[num] += dp[i]

    return dp[n]


print(func(10))
