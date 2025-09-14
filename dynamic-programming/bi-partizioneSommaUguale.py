"""Dato un insieme S di n interi positivi, progettare un algoritmo che restituisca True se esiste una partizione
di S in due sotto-insiemi la cui somma degli elementi di entrambi sia uguale e False altrimenti.

cioè esiste un sotto insieme di elementi che somma a tot//2 dove tot è la somma totale dell'insieme
infatti se la somma totale è dispari non può esistere una tale partizione"""

import numpy as np


def func(s: list[int]):
    tot = sum(s)
    if tot & 1:
        return False
    tot >>= 1
    n = len(s)
    # dp[i][j] = riesco a sommare a j considerando al più i primi i elementi
    dp = np.zeros((n + 1, tot + 1), dtype=bool)
    dp[:, 0] = True
    for i in range(1, n + 1):
        for j in range(1, tot + 1):
            cur_val = s[i - 1]
            dp[i][j] = dp[i - 1][j]
            if cur_val <= j:
                dp[i][j] = dp[i - 1][j - cur_val] or dp[i][j]
    return dp[n][tot]


"""
func(S):
    tot = sum(S)
    s = list[S]
    if tot %2 == 1:
        return False

    half = tot // 2
    
    n = len(S)
    
    dp = matrice (n+1) * (half+1) inizializzata a False #dp[i][j] = True sse posso sommare a j usando al più i primi i elementi
    dp[0][0] = True

    for i in 1 .. n + 1
        for j in 1 .. half + 1
            if dp[i-1][j] == True
                dp[i][j] = True
            else if s[i - 1] <= j
                dp[i][j] = dp[i-1][j - s[i - 1]]

    return dp[-1][-1]

    
 """
