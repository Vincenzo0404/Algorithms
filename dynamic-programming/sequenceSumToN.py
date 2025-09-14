"""
Dati in input i tre numeri interi non negativi x1, x2, x3 e un numero n, dare lo pseudo-
codice di un algoritmo che in O(n) trovi il numero di sequenze composte da x1, x2, x3 (anche ripetuti)
la cui somma degli elementi è n.

Ad esempio, per x1 = 2, x2 = 4, x3 = 8 e n = 10, l’output deve essere 10. Difatti, le
sequenze possibili di somma 10 sono:
2, 8   8, 2   2, 4, 4    4, 2, 4    4, 4, 2    2, 2, 2, 4    2, 2, 4, 2   2, 4, 2, 2   4, 2, 2, 2    2, 2, 2, 2, 2
"""


def nseq(nums: list[int], n):

    dp = [0] * (n + 1)  # dp[i] = numero di sequenze che sommano a i
    dp[0] = 1

    for i in range(1, n + 1):
        for num in nums:
            if num <= i:
                dp[i] += dp[i - num]
    return dp[n]


# --- Test 2: un solo numero possibile ---
# nums = [2], n = 2 → solo [2]
assert nseq([2], 2) == 1
# n = 4 → [2,2]
assert nseq([2], 4) == 1
# n = 3 → impossibile
assert nseq([2], 3) == 0

# --- Test 3: due numeri ---
# nums = [1,2], n = 3 → sequenze possibili:
# [1,1,1], [1,2], [2,1] → 3
assert nseq([1, 2], 3) == 3

# --- Test 4: esempio della consegna ---
# nums = [2,4,8], n = 10
# sequenze possibili = 10
assert nseq([2, 4, 8], 10) == 10

# --- Test 5: ordine importa ---
# nums = [1,2], n = 4
# sequenze: [1,1,1,1], [1,1,2], [1,2,1], [2,1,1], [2,2] → 5
assert nseq([1, 2], 4) == 5

# --- Test 6: numero zero nell’input ---
# nums = [0,1], n = 2 → attenzione: 0 può creare loop, quindi ignoriamo 0
# sequenze valide: [1,1] → 1
assert nseq([0, 1], 2) == 1

# --- Test 7: input grande ---
# nums = [1,2,3], n = 5
# conteggio corretto (ordine importa) = 13
assert nseq([1, 2, 3], 5) == 13

print("Tutti i test superati!")
